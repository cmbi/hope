import datetime
import logging

from bson.objectid import ObjectId
from celery import current_app as celery_app
from celery.signals import setup_logging, task_failure, task_prerun

from hope.domain.method import (is_swissprot_good_enough,
                                select_best_pdb, select_best_swissprot,
                                select_best_uniprot,
                                select_best_swissprot_uniprot)
from hope.domain.models import get_aa_code_for_letter
from hope.domain import imager, modeler
from hope.domain.aligner import align_features, get_aligned_position
from hope.domain.features.providers.esp import EspFeatureProvider
from hope.domain.features.providers.interpro import InterproFeatureProvider
from hope.domain.features.providers.kmad import KmadFeatureProvider
from hope.domain.features.providers.pisa import PisaFeatureProvider
from hope.domain.features.providers.uniprot import UniprotFeatureProvider
from hope.domain.features.providers.whatif import WhatifFeatureProvider
from hope.domain.features.providers.xssp import HsspFeatureProvider
from hope.domain.features.providers.reprof import ReprofFeatureProvider
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.sequence.providers.user import UserSequenceProvider
from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
from hope.domain.sequence.providers.pdb import PdbSequenceProvider
from hope.log import JobFilter
from hope.services.mrs import mrs_blast
from hope.services.whatif import whatif
from hope.storage import Gateway, storage
from hope.cleanup import cleanup_report_files

from hope.models.job import Job

_log = logging.getLogger(__name__)


@task_failure.connect
def task_failure_handler(task_id, exception, *args, **kwargs):
    """
    Cancel all running tasks when a task in the workflow fails.
    """
    _log.info("Task {} failed: {}".format(task_id, exception))

    # TODO: Use job model to get this information
    # TODO: revoke(terminate=True) is actually considered bad. Find another
    #       way.

    report = storage.find_one('reports', {'tasks.id': task_id})
    if report is not None:
        workflow_id = report['workflow_id']
        _log.info("Revoking workflow {}".format(workflow_id))

        # XXX: Workaround because celery doesn't support revoking tasks by
        # revoking the workflow.
        from hope.application import celery
        for task in report['tasks']:
            if task['id'] is None or task['id'] == task_id:
                continue
            async_result = celery.AsyncResult(task['id'])
            async_result.revoke(terminate=True)


@task_prerun.connect
def task_prerun_handler(task_id, task, *args, **kwargs):
    # Get the report id
    job_id = None
    for task_arg in kwargs['args']:
        if isinstance(task_arg, ObjectId):
            job_id = task_arg

    job_filter = JobFilter(job_id)
    from hope.factory import sh
    sh.addFilter(job_filter)
    formatter = logging.Formatter(
        '%(asctime)s - %(processName)s - %(name)s - %(job_id)s - %(levelname)s - %(message)s')
    sh.setFormatter(formatter)

    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    job = Job.objects(id=job_id).get()
    job.tasks.append({task.name.split('.')[-1], task_id})
    job.save()


@setup_logging.connect
def setup_logging_handler(*args, **kwargs):
    # By default, celery creates a StreamHandler on the root logger, which
    # results in duplicate log messages.
    #
    # Handling this signals allows us to control the loggers created and
    # prevent duplicate logging.
    #
    # For now, no loggers are created in celery.
    pass


@celery_app.task(queue='hope_blast')
def blast_pdb(job_id, sequence, position):
    """
    Blast the PDB with the given sequence and choose the the best PDB from the
    results.

    :param sequence: The protein sequence to blast;
    :param position: The position within sequence of the mutation;
    :return: A single blast hit that has been chosen as the best.
    """
    _log.info("Blasting PDB")
    try:
        results = mrs_blast.blast(sequence, "pdb")
    except Exception as e:
        if "does not exist in databank pdbfinder2" in e.message:
            _log.warn(str(e))
            return None
        _log.error(str(e))
        raise

    if 'hits' not in results:
        return None

    _log.info("Found {} hits in PDB".format(len(results['hits'])))

    best = select_best_pdb(results['hits'], position)
    _log.info("Best PDB is '{}'".format(best['id'] if best else None))
    if best is None:
        return None

    blast_hit = BlastHit(databank='pdb', ac_code=best['id'],
                         hit_type=best['hit_type'],
                         sequence_id=best['sequenceId'])
    blast_hit.hsps = best['hsps']
    blast_hit.save()

    job = Job.objects(id=job_id).get()
    job.blast_hit_pdb = blast_hit

    # TODO: Either return the blast_hit object or the id
    return best


@celery_app.task(queue='hope_blast')
def blast_swissprot_uniprot(job_id, sequence, position):
    _log.info("Blasting swissprot")
    results = mrs_blast.blast(sequence, "sprot")

    if 'hits' not in results:
        return None

    _log.info("Found {} hits in swissprot".format(len(results)))
    best_sprot = select_best_swissprot(results['hits'], position)
    _log.info("Best sprot is '{}'".format(best_sprot['id']
                                          if best_sprot else None))

    # If the swissprot hit is good enough, avoid a potentially lengthy uniprot
    # service call.
    if is_swissprot_good_enough(best_sprot):
        best = best_sprot
    else:
        _log.info("Blasting uniprot")
        results = mrs_blast.blast(sequence, "uniprot")
        _log.info("Found {} hits in uniprot".format(len(results)))
        best_uniprot = select_best_uniprot(results['hits'], position)
        _log.info("Best uniprot is '{}'".format(best_uniprot['id']
                                                if best_uniprot else None))
        best = select_best_swissprot_uniprot(best_sprot, best_uniprot)

    _log.info("Best sprot/uniprot is '{}'".format(best['id'] if best else None))
    if best is None:
        return None

    blast_hit = BlastHit(databank='swu', ac_code=best['id'],
                         hit_type=best['hit_type'],
                         sequence_id=best['sequenceId'])
    blast_hit.hsps = best['hsps']
    blast_hit.save()

    job = Job.objects(id=job_id).get()
    job.blast_hit_swu = blast_hit

    # TODO: Either return the blast_hit object or the id
    return best


@celery_app.task(queue='hope_features')
def get_kmad_features(job_id, sequence, position, mutation):
    _log.info("Getting KMAD features")
    # TODO: Temporarily skip kmad features because it's failing a lot
    #features = KmadFeatureProvider.get_features(sequence, position, mutation)
    features = []

    _log.info("Obtained {} features from KMAD".format(len(features)))
    if len(features) == 0:
        return

    map(lambda f: f.save(), features)
    job = Job.objects(id=job_id).get()
    job.features.extend(features)
    job.save()


@celery_app.task(queue='hope_features')
def get_structure_features(pdb_blast_hit, job_id, sequence, position):
    _log.info("Getting structure features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    if pdb_blast_hit is None:
        return None
    assert pdb_blast_hit['hit_type'] in ['STRUCTURE', 'TEMPLATE']

    # If the pdb hit is a template, first build the model based on the template,
    # then get structure features.
    ac_code = pdb_blast_hit['id']
    source = 'pdb'
    # TODO: Use enum here
    if pdb_blast_hit['hit_type'] == 'TEMPLATE':
        # TODO: Pass template to yasara
        model = modeler.from_sequence(sequence, position)
        if model is None:
            return
        ac_code = model['ac_code']
        source = 'yasara'
    assert ac_code is not None

    features = WhatifFeatureProvider.get_features(ac_code)
    _log.info("Found {} features in whatif".format(len(features)))
    if len(features) == 0:
        return

    source_sequence = WhatifSequenceProvider.get_sequence(ac_code)
    aligned_features = align_features(sequence, source_sequence, features)

    map(lambda f: f.save(), aligned_features)
    job = Job.objects(id=job_id).get()
    job.features.extend(aligned_features)
    job.save()

    return ac_code, source


@celery_app.task(queue='hope_features')
def get_uniprot_features(uniprot_blast_hit, job_id):
    _log.info("Getting uniprot features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    if uniprot_blast_hit is None:
        return

    features = UniprotFeatureProvider.get_features(uniprot_blast_hit['id'])
    _log.info("Found {} features in uniprot".format(len(features)))
    if len(features) == 0:
        return

    sequence = UserSequenceProvider.get_sequence(report_id)
    source_sequence = UniprotSequenceProvider.get_sequence(uniprot_blast_hit['id'])
    aligned_features = align_features(sequence, source_sequence, features)

    map(lambda f: f.save(), aligned_features)
    job = Job.objects(id=job_id).get()
    job.features.extend(aligned_features)
    job.save()


@celery_app.task(queue='hope_features')
def get_reprof_features(uniprot_blast_hit, job_id):
    _log.info("Gettings reprof features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    if uniprot_blast_hit is None:
        return

    sequence = UniprotSequenceProvider.get_sequence(uniprot_blast_hit['id'])

    features = ReprofFeatureProvider.get_features(sequence)
    _log.info("Found {} features in reprof".format(len(features)))
    if len(features) == 0:
        return

    sequence = UserSequenceProvider.get_sequence(report_id)
    source_sequence = UniprotSequenceProvider.get_sequence(uniprot_blast_hit['id'])
    aligned_features = align_features(sequence, source_sequence, features)

    map(lambda f: f.save(), aligned_features)
    job = Job.objects(id=job_id).get()
    job.features.extend(aligned_features)
    job.save()


@celery_app.task(queue='hope_features')
def get_pisa_features(pdb_blast_hit, job_id):
    _log.info("Getting pisa features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    if pdb_blast_hit is None:
        return

    features = PisaFeatureProvider.get_features(pdb_blast_hit['id'])
    _log.info("Found {} features in pisa".format(len(features)))
    if len(features) == 0:
        return

    sequence = UserSequenceProvider.get_sequence(report_id)
    source_sequence = WhatifSequenceProvider.get_sequence(pdb_blast_hit['id'])
    aligned_features = align_features(sequence, source_sequence, features)

    map(lambda f: f.save(), aligned_features)
    job = Job.objects(id=job_id).get()
    job.features.extend(aligned_features)
    job.save()


@celery_app.task(queue='hope_features')
def get_interpro_features(job_id, sequence):
    _log.info("Getting interpro features")

    features = InterproFeatureProvider.get_features(sequence)
    _log.info("Found {} features in interpro".format(len(features)))
    if len(features) == 0:
        return

    map(lambda f: f.save(), features)
    job = Job.objects(id=job_id).get()
    job.features.extend(features)
    job.save()


@celery_app.task(queue='hope_features')
def get_esp_features(uniprot_blast_hit, job_id):
    _log.info("Getting ESP features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    if uniprot_blast_hit is None:
        return

    features = EspFeatureProvider.get_features(uniprot_blast_hit['id'])
    _log.info("Found {} features in esp".format(len(features)))
    if len(features) == 0:
        return

    sequence = UserSequenceProvider.get_sequence(report_id)
    source_sequence = UniprotSequenceProvider.get_sequence(uniprot_blast_hit['id'])
    aligned_features = align_features(sequence, source_sequence, features)

    map(lambda f: f.save(), features)
    job = Job.objects(id=job_id).get()
    job.features.extend(features)
    job.save()


@celery_app.task(queue='hope_features')
def get_hssp_features(structure_model_data, job_id):
    _log.info("Getting HSSP features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    if structure_model_data is None:
        return

    _log.info("Getting hssp features for '{}'".format(structure_model_data))

    # Get the HSSP features using either the PDB id as input, or the model's
    # sequence.
    job = Job.objects(id=job_id).get()
    if structure_model_data[1] == 'pdb':
        best_pdb = job.blast_hit_pdb
        assert best_pdb is not None
        chain = best_pdb.sequence_id

        sequence = WhatifSequenceProvider.get_sequence(structure_model_data[0], chain)
        features = HsspFeatureProvider.get_features('pdb_id', structure_model_data[0])
    elif structure_model_data[1] == 'yasara':
        sequence = WhatifSequenceProvider.get_sequence(structure_model_data[0])
        features = HsspFeatureProvider.get_features('sequence', sequence)
    else:
        assert False

    _log.info("Found {} features in hssp".format(len(features)))
    if len(features) == 0:
        return

    aligned_features = align_features(job.sequence, sequence, features)

    map(lambda f: f.save(), aligned_features)
    job.features.extend(features)
    job.save()


@celery_app.task(queue='hope_media')
def create_stills(structure_model_data, job_id, position, mutant):
    _log.info("Creating stills")

    assert len(mutant) == 1

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    if structure_model_data is None:
        return

    pdb_content = whatif.call('DownloadPDB', structure_model_data[0])

    # The yasara macro script requires the chain, residue number and insertion
    # code to uniquely identify a residue in a PDB file. In order to get these
    # values, the pdb/model sequence is aligned with the user sequence so the
    # user position can be found in the pdb/model sequence. The pdb file is
    # then parsed to find the record corresponding to that number.
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    user_sequence = report['sequence']
    stmo_sequence = PdbSequenceProvider.get_sequence(pdb_content)
    aligned_position = get_aligned_position(user_sequence, stmo_sequence,
                                            position)

    if aligned_position is None:
        _log.info("Position not found in model/structure." +
                  "Skipping image creation.")
        return

    mutant_code = get_aa_code_for_letter(mutant)

    _log.info("Creating stills for '{}' at pos '{}' for mutant '{}'".format(
              structure_model_data[0], aligned_position, mutant))

    image_files = imager.create_stills(pdb_content, aligned_position,
                                       mutant_code)
    storage.update('reports', {'_id': report_id},
                   {'$set': {'stills': image_files}})


@celery_app.task(queue='hope_media')
def create_movies(structure_model_data, job_id, position, mutant):
    _log.info("Creating movies")

    assert len(mutant) == 1

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    if structure_model_data is None:
        return

    pdb_content = whatif.call('DownloadPDB', structure_model_data[0])

    # The yasara macro script requires the chain, residue number and insertion
    # code to uniquely identify a residue in a PDB file. In order to get these
    # values, the pdb/model sequence is aligned with the user sequence so the
    # user position can be found in the pdb/model sequence. The pdb file is
    # then parsed to find the record corresponding to that number.
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    user_sequence = report['sequence']
    stmo_sequence = PdbSequenceProvider.get_sequence(pdb_content)
    aligned_position = get_aligned_position(user_sequence, stmo_sequence,
                                            position)

    if aligned_position is None:
        _log.info("Position not found in model/structure." +
                  "Skipping movie creation.")
        return

    # pdb_start_pos = pdb.get_pdb_residue_start_position(pdb_content)
    # adjusted_position = aligned_position - (pdb_start_pos - 1)
    mutant_code = get_aa_code_for_letter(mutant)

    _log.info("Creating movies for '{}' at pos '{}' for mutant '{}'".format(
              structure_model_data[0], aligned_position, mutant))

    image_files = imager.create_movies(pdb_content, aligned_position,
                                       mutant_code)
    storage.update('reports', {'_id': report_id},
                   {'$set': {'movies': image_files}})


@celery_app.task
def remove_old_reports():
    _log.info("Removing old reports")

    reports = storage.find('reports', {
        'created_on': {
            '$lt': datetime.datetime.utcnow() - datetime.timedelta(days=30)
        }
    })

    for report in reports:
        cleanup_report_files (report)

        sequences = storage.find('sequences', {'report_id': report['_id']})
        for sequence in sequences:
            storage.remove('features', {'sequence_id': sequence['_id']})
        storage.remove('sequences', {'report_id': report['_id']})

    storage.remove('reports', {
        'created_on': {
            '$lt': datetime.datetime.utcnow() - datetime.timedelta(days=30)
        }
    })

    _log.info("Removed {} old reports".format(len(reports)))
