import datetime
import logging
import traceback
from requests.exceptions import HTTPError, ConnectionError as RequestsConnectionError
from urllib3.exceptions import ReadTimeoutError

from bson.objectid import ObjectId
from celery import current_app as celery_app
from celery.signals import (setup_logging, task_failure, task_prerun,
                            task_postrun)

from hope.domain.method import (is_swissprot_good_enough,
                                select_best_pdb, select_best_of2_pdb,
                                select_best_swissprot,
                                select_best_uniprot,
                                filter_by_id,
                                select_best_swissprot_uniprot,
                                calc_required_modeling_percentage,
                                get_uniprot_ac)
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
from hope.domain.features.providers.dbnsfp import DbnsfpFeatureProvider
from hope.log import ReportFilter
from hope.models import AminoAcid, ModelingMethod
from hope.services.mrs import mrs_blast, mrs_search
from hope.services.rcsb import rcsb
from hope.services.whatif import whatif, pdb_downloader
from hope.storage import Gateway, storage
from hope.cleanup import cleanup_report_files
from hope.services.types import (ServiceError, RecoverableServiceError,
                                 TimeoutError as HopeTimeoutError,
                                 RestartWorkflowError)
from hope.domain.types import StructuralAlignmentError
from hope.services.helpers.cache import cache_manager as cm
from hope.services.mail import mail
from hope.controllers.image import get_image_info

from hope.controllers.blacklist import blacklist_add_entry, blacklist_has_entry
from hope.controllers.structure import reports_problem_structure
from hope.controllers.report import (recreate_report,
                                     get_modeling_method,
                                     get_status, get_overal_status,
                                     get_user_submitted_uniprot_ac,
                                     get_user_submitted_structure,
                                     forget_structure_unless_user_submitted)

from hope.controllers.inspect import inspect
from hope.models.structure import (PdbStructureRepresentation,
                                   YasaraHomologyModelRepresentation,
                                   AFStructureRepresentation)

_log = logging.getLogger(__name__)


@task_failure.connect
def task_failure_handler(task_id, exception, *args, **kwargs):
    """
    Cancel all running tasks when a task in the workflow fails,
    or restart the entire workflow.
    """

    warning = "Task {} failed: {} {}".format(task_id, type(exception), exception)
    if 'traceback' in kwargs:
        warning += '\n' + ''.join(traceback.format_tb(kwargs['traceback']))

    _log.warning(warning)

    report = storage.find_one('reports', {'tasks.id': task_id})

    task_name = None
    for task in report['tasks']:
        if task['id'] == task_id:
            task_name = task['name']
            break

    if report is not None and isinstance(exception, RestartWorkflowError):
        recreate_report(report)
        return

    if report is not None and task_name not in ["create_stills", "create_movies"]:
        workflow_id = report['workflow_id']
        _log.info("Revoking workflow {}, because of {}".format(workflow_id, task_name))

        # XXX: Workaround because celery doesn't support revoking tasks by
        # revoking the workflow.
        from hope.application import celery
        for task in report['tasks']:
            if task['id'] is None or task['id'] == task_id:
                continue
            async_result = celery.AsyncResult(task['id'])
            async_result.revoke(terminate=True)

    if type(exception) in [ServiceError, RecoverableServiceError,
                           HopeTimeoutError, HTTPError]:
        storage.update('reports', {'tasks.id': task_id},
                       {'$set': {'tasks.$.error': "service_error"}})
    elif type(exception) == StructuralAlignmentError:
        storage.update('reports', {'tasks.id': task_id},
                       {'$set': {'tasks.$.error': "structural_alignment_error"}})
    else:
        storage.update('reports', {'tasks.id': task_id},
                       {'$set': {'tasks.$.error': "internal_error"}})


@task_prerun.connect
def task_prerun_handler(task_id, task, *args, **kwargs):
    try:
        # Get the report id
        report_id = None
        for task_arg in kwargs['args']:
            if isinstance(task_arg, ObjectId):
                report_id = task_arg

        report_filter = ReportFilter(report_id)
        from hope.factory import sh, file_handler
        sh.addFilter(report_filter)
        file_handler.addFilter(report_filter)
        formatter = logging.Formatter(
            '%(asctime)s - %(processName)s - %(name)s - %(report_id)s - %(levelname)s - %(message)s')
        sh.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        task_name = task.name.split('.')[-1]

        _log.debug(f"report {report_id} task {task_name} will get id {task_id}")

        # XXX: Put the task id in the database so the status can be retrieved later
        # This is a workaround for a bug in celery. See report.py.
        storage.update('reports',
                       {'_id': report_id, 'tasks.name': task_name},
                       {'$set': {'tasks.$.id': task_id}})

    except Exception as e:
        task_failure_handler(task_id, e, *args, **kwargs)


@task_postrun.connect
def task_postrun_handler(task_id, task, *args, **kwargs):
    try:
        _log.debug("running postrun handler")

        report = storage.find_one('reports', {'tasks.id': task_id})

        if report is not None:

            _log.debug("getting overal status")

            report_status = get_overal_status(get_status(report))

            if report_status == 'SUCCESS':

                _log.debug("getting image info")

                info = get_image_info(report)

                _log.debug("got image info {}".format(info))

                if info.has_missing_images():
                    _log.debug("sending image mail")

                    from hope.application import app as flask_app
                    try:
                        mail.send("HOPE Error Notification", flask_app.config['NOTIFICATION_SENDER'],
                                  [flask_app.config["ADMINISTRATOR_EMAIL"]],
                                  "Images are missing in job {}\n{}".format(report['_id'], info.get_text()))
                    except:
                        _log.error(traceback.format_exc())

            if 'notification_emails' in report:

                if report_status == "SUCCESS":
                    report_url = '/'.join([celery_app.conf['HOPE_URL'], 'report', str(report['_id']), ''])

                    mail.send("Report Success",
                              celery_app.conf['NOTIFICATION_SENDER'],
                              report['notification_emails'],
                              "Dear HOPE user,\nyour HOPE report is finished. You can see it at {}"
                              .format(report_url))

                    storage.update('reports', {'tasks.id': task_id}, {'$set': {'notification_emails': []}})

                elif report_status in ["FAILURE", "REVOKED"]:
                    mail.send("Report Failure",
                              celery_app.conf['NOTIFICATION_SENDER'],
                              report['notification_emails'],
                              "Dear HOPE user,\nyour report with id {} has failed. We will try our best to solve this issue."
                              .format(report['_id']))

                    storage.update('reports', {'tasks.id': task_id}, {'$set': {'notification_emails': []}})

    except Exception as e:
        task_failure_handler(task_id, e, *args, **kwargs)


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


@celery_app.task(queue='hope_blast',
                 autoretry_for=(RecoverableServiceError,),
                 retry_kwargs={'max_retries': 5})
def blast_pdb(report_id: str, user_sequence: str, user_position: int, modeling_method: ModelingMethod):
    """
    Blast the pdbfinder with the given sequence and choose the best hit from the
    results
    :param report_id: The id of the report;
    :param user_sequence: The protein sequence to blast;
    :param user_position: The position within sequence of the mutation;
    :param modeling_method: what method to use for homology modeling
    :return: A single blast hit that has been chosen as the best.
    """

    _log.info(f"blast pdb task with {user_sequence} {user_position} and modeling method {modeling_method}")

    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("user_position {} out of range 1-{}".format(user_position, len(user_sequence)))

    _log.debug("blast pdb for {} {}".format(user_sequence, user_position))

    # Was a structure already submitted with the sequence?
    # Look in storage for old report, structure is pdb id?
    structure = get_user_submitted_structure(report_id)

    # This step will be ignored when doing new jobs, is used for existing reports I think
    if structure is not None and structure['chain'] is not None:
        _log.debug("using user-submitted structure {} instead of blasting".format(structure['ac_code']))
        _log.debug("this is everything that is in structure {}".format(structure))

        if "-F" in structure['id']:
            Gateway.insert_sequence(structure['ac_code'], 'alphafold-human', report_id, chain=structure['chain'])

        else:
            Gateway.insert_sequence(structure['ac_code'], 'pdb', report_id, chain=structure['chain'])

        return {'id': structure['ac_code'],
                'hit_type': 'STRUCTURE',
                'sequenceId': structure['chain']
                }

    _log.info("Blasting PDB")

    if modeling_method is None:
        report = storage.find_one('reports', {"_id": report_id})
        modeling_method = get_modeling_method(report)

    # Check if pdb gives any hits else check af database. To run AF database only,
    # switch the comment from the results around.
    # Do two separate database searches in PDB and alphafold-human
    # results = mrs_blast.blast(user_sequence, "alphafold-human")
    results = mrs_blast.blast(user_sequence, "pdbfinder")
    if 'hits' in results:
        hits = results['hits']
    else:
        hits = []

    if modeling_method == ModelingMethod.ALPHAFOLD:
        af_results = mrs_blast.blast(user_sequence, "alphafold-human")
        if 'hits' in af_results:
            af_hits = af_results['hits']
    else:
        af_hits = []

    # When there is already a structure, speed up the select best pdb process
    if structure is not None and structure['ac_code'] is not None:
        hits = filter_by_id(hits, structure['ac_code'])
        af_hits = filter_by_id(af_hits, structure['ac_code'])

    _log.info("Found {} hits in pdbfinder".format(len(hits)))

    if modeling_method == ModelingMethod.ALPHAFOLD:
        _log.info("Found {} hits in AF pdbfinder".format(len(af_hits)))

    _log.info(f"checking whether {modeling_method} == {ModelingMethod.ALPHAFOLD} : {modeling_method == ModelingMethod.ALPHAFOLD}")

    # select_best_of2_pdb goes to method.py where it checks for usability of structure
    # The decision tree is located in method.py, only one pdb hit will return.
    if modeling_method == ModelingMethod.ALPHAFOLD:

        _log.info(f"selecting best of {len(hits)} PDB and {len(af_hits)} ALPHAFOLD for position {user_position}")

        best_pdb = select_best_of2_pdb(hits, af_hits, user_position)
    else:
        _log.info(f"selecting best of {len(hits)} PDB for position {user_position}")

        best_pdb = select_best_pdb(hits, user_position)

    _log.info("Best PDB is '{}'".format(best_pdb['id'] if best_pdb else None))
    if best_pdb is None:
        storage.update('reports', {'_id': report_id}, {
            '$set': {'structure': None, 'model': None}
        })
        return None

    # Download pdb file from the correct database
    # AlphaFold id's are made up of {"UniProt id" + "-Fx"} where x = ≥1
    if "-F" in best_pdb['id']:

        # For downloading the AF PDB from the website "AF-" has to be put in front of the id
        pdb_file = rcsb.get_af_pdb_file(best_pdb['id'])
        #pdb_file = mrs_search.call("GetEntry", "alphafold-human", best_pdb['id'])

    # best_pdb['id'] is the pdb id e.g. 6bkx or when it is an AF hit e.g. O75874-F1
    if "-F" in best_pdb['id']:

        whatif_id = whatif.upload_pdb(pdb_file)

        # Add AF sequence to database
        Gateway.insert_sequence(whatif_id, 'alphafold-human', report_id, chain=best_pdb['sequenceId'])

        # Set alphafold hit to true in the report_id dict in storage
        storage.update('reports', {'_id': report_id},
                       {'$set': {'alphafold_hit': True,
                                 'whatif_id': whatif_id}})
    else:
        # Add sequence to database
        Gateway.insert_sequence(best_pdb['id'], 'pdb', report_id, chain=best_pdb['sequenceId'])

        # Set alphafold hit to false in the report_id dict in storage
        storage.update('reports', {'_id': report_id},
                       {'$set': {'alphafold_hit': False}})

    # This works for PDB and AF2
    if best_pdb['hit_type'] == 'STRUCTURE':
        storage.update('reports', {'_id': report_id}, {
            '$set': {
                'structure': {
                    'ac_code': best_pdb['id'],
                    'chain': best_pdb['sequenceId']
                }
            }
        })
    elif best_pdb['hit_type'] == 'TEMPLATE':
        required_identity = calc_required_modeling_percentage(best_pdb)
        storage.update('reports', {'_id': report_id}, {
            '$set': {
                'structure': None,
                'model': {
                    'file_path': None,
                    'template': {
                        'ac_code': best_pdb['id'],
                        'chain': best_pdb['sequenceId'],
                        'identity': best_pdb['hsps'][0]['identity'],
                        'required_identity': required_identity,
                    }
                }
            }
        })

    _log.debug("chosen best pdb {}".format(best_pdb))

    # Add best pdb hit to database
    storage.update('reports', {'_id': report_id},
                   {'$set': {'best_blast_pdb': best_pdb}})

    return best_pdb


@celery_app.task(queue='hope_blast',
                 autoretry_for=(RecoverableServiceError,),
                 retry_kwargs={'max_retries': 50})
def blast_swissprot_uniprot(report_id, user_sequence, user_position):
    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("user_position {} out of range 1-{}".format(user_position, len(user_sequence)))

    # Was an uniprot id submitted with the sequence?
    uniprot_ac = get_user_submitted_uniprot_ac(report_id)
    if uniprot_ac is not None:
        _log.debug("using user-submitted uniprot entry {} instead of blasting".format(uniprot_ac))

        Gateway.insert_sequence(uniprot_ac, 'uniprot', report_id)
        return {'id': uniprot_ac, 'ac': get_uniprot_ac('uniprot', uniprot_ac)}

    _log.info("Blasting swissprot")
    results = mrs_blast.blast(user_sequence, "sprot")

    if 'hits' not in results:
        return None

    hits = results['hits']

    _log.info("Found {} hits in swissprot".format(len(hits)))
    best_sprot = select_best_swissprot(hits, user_position)
    _log.info("Best sprot is '{}'".format(best_sprot['id']
                                          if best_sprot else None))

    # If the swissprot hit is good enough, avoid a potentially lengthy uniprot
    # service call.
    if is_swissprot_good_enough(best_sprot):
        best = best_sprot
        best['ac'] = get_uniprot_ac('sprot', best_sprot['id'])
    else:
        _log.info("Blasting uniprot")
        results = mrs_blast.blast(user_sequence, "uniprot")

        if 'hits' not in results:
            return None

        hits = results['hits']

        _log.info("Found {} hits in uniprot".format(len(hits)))
        best_uniprot = select_best_uniprot(hits, user_position)
        _log.info("Best uniprot is '{}'".format(best_uniprot['id']
                                                if best_uniprot else None))
        best = select_best_swissprot_uniprot(best_sprot, best_uniprot)
        if best is not None:
            if best_sprot is not None and best['id'] == best_sprot['id']:
                best['ac'] = get_uniprot_ac('sprot', best_sprot['id'])
            elif best_uniprot is not None and best['id'] == best_uniprot['id']:
                best['ac'] = get_uniprot_ac('uniprot', best_uniprot['id'])

    _log.info("Best sprot/uniprot is '{}'".format(best['id'] if best else None))
    if best is None:
        return None

    # Add sequence to database
    Gateway.insert_sequence(best['id'], 'uniprot', report_id)

    # Add best uniprot hit to database
    storage.update('reports', {'_id': report_id},
                   {'$set': {'best_blast_su': best}})

    return best


@celery_app.task(queue='hope_kmad',
                 autoretry_for=(HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 5})
def get_kmad_features(report_id, user_sequence, user_position, mutation):
    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("position {} out of range 1-{}".format(user_position, len(user_sequence)))

    _log.info("Getting KMAD features")
    features = []  # KmadFeatureProvider.get_features(user_sequence, user_position, mutation)

    _log.info("Obtained {} features from KMAD".format(len(features)))
    if len(features) == 0:
        return

    # Add features to database for source sequence
    Gateway.insert_features(features, 'user', report_id)


@celery_app.task(queue='hope_models',
                 autoretry_for=(RecoverableServiceError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 5})
def get_structure_features(pdb_blast_hit, report_id, user_sequence, user_position):
    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("position {} out of range 1-{}".format(user_position, len(user_sequence)))

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    if pdb_blast_hit is None:
        return None

    _log.info("Getting structure features with {} blast hit {}"
              .format(pdb_blast_hit['hit_type'], pdb_blast_hit['id']))

    assert pdb_blast_hit['hit_type'] in ['STRUCTURE', 'TEMPLATE']

    # If the pdb hit is a template, first build the model based on the template,
    # then get structure features.

    # pdb_blast_hit['id'] is the pdb id
    # Made ac_code obsolete in this function, so now it is dynamic with the use of whatif code.
    # Hommod does not like this because it uses pdb id as an optional input, so I disabled that for AF.

    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    af_hit = report['alphafold_hit']

    # sequenceId is the chain e.g. 'A'
    structure_model_data = None
    if af_hit is True and pdb_blast_hit['hit_type'] == 'STRUCTURE':
        ac_code = report['whatif_id']
        structure_model_data = AFStructureRepresentation(ac_code, pdb_blast_hit['sequenceId'])

    elif af_hit is False and pdb_blast_hit['hit_type'] == 'STRUCTURE':
        ac_code = pdb_blast_hit['id']
        structure_model_data = PdbStructureRepresentation(ac_code, pdb_blast_hit['sequenceId'])

    elif pdb_blast_hit['hit_type'] == 'TEMPLATE':
        # create model from template
        # Hommod does not like random whatif id's, has to be pdb id or nothing.
        template_id = None
        if af_hit is True:
            template_id = None
        elif af_hit is False:
            template_id = "{}_{}".format(pdb_blast_hit['id'], pdb_blast_hit['sequenceId'])

        try:
            model = modeler.from_sequence(user_sequence, user_position, template_id)
        except ServiceError as e:
            storage.update('reports', {'_id': report_id}, {
                '$set': {'model.error': str(e)}
            })

            _log.debug("got error from modeler: " + str(e))

            # Maybe program so that pdb id's and AF id are blacklisted.
            # On the other hand, AF models should all be ok
            # if reports_problem_structure(e) and not blacklist_has_entry(ac_code):
            if reports_problem_structure(e) and not blacklist_has_entry(pdb_blast_hit['id']):
                _log.debug("{} is not yet in blacklist".format(pdb_blast_hit['id']))
                # _log.debug("{} is not yet in blacklist".format(ac_code))

                blacklist_add_entry(pdb_blast_hit['id'])
                # blacklist_has_entry(ac_code)

                forget_structure_unless_user_submitted(report_id)
                raise RestartWorkflowError(str(e))

            # Continue without a model.
            return None

        if model is None:
            storage.update('reports', {'_id': report_id}, {
                '$set': {'model': None}
            })
            return None

        # update report with model
        storage.update('reports', {'_id': report_id}, {
            '$set': {'model.file_path': model['file_path']}
        })

        # upload model to whatif
        with open(model['file_path'], 'r') as f:
            model_content = f.read()
        cm.disable()
        ac_code = whatif.upload_pdb(model_content)
        cm.enable()

        structure_model_data = YasaraHomologyModelRepresentation(pdb_blast_hit['id'],
                                                                 model['file_path'], ac_code,
                                                                 pdb_blast_hit['sequenceId'])
        # structure_model_data = YasaraHomologyModelRepresentation(pdb_blast_hit['id'],
        #                                                        model['file_path'], ac_code,
        #                                                        pdb_blast_hit['sequenceId'])
        try:
            Gateway.insert_sequence(ac_code, structure_model_data.get_source(), report_id,
                                    chain=structure_model_data.chain)
            # Gateway.insert_sequence(ac_code, structure_model_data.get_source(), report_id,
            # chain=structure_model_data.chain)
        except ServiceError as e:
            if 'Could not link file' in str(e):
                cm.delete(whatif.upload_pdb, model_content)
                return structure_model_data
            else:
                raise
    # assert ac_code is not None
    assert ac_code is not None

    # features = WhatifFeatureProvider.get_features(ac_code)
    features = WhatifFeatureProvider.get_features(ac_code)

    _log.info("Found {} features in whatif".format(len(features)))

    if len(features) > 0:
        source_sequence = WhatifSequenceProvider.get_sequence(ac_code)

        # Add features to database for source sequence
        Gateway.insert_features(features, structure_model_data.get_source(), report_id)
        aligned_features = align_features(user_sequence, source_sequence, features)
        Gateway.insert_features(aligned_features, 'user', report_id)

    if structure_model_data is not None:
        expected_stills = ['overview.png', 'grey.png', 'zoom.png',
                           'zoom2.png', 'zoom3.png']
        expected_movies = ['turning.gif', 'morphing.gif']
        storage.update('reports', {'_id': report_id},
                       {'$set': {'stills': expected_stills,
                                 'movies': expected_movies}})

    # _log.debug("returning structure {}".format(structure_model_data))
    return structure_model_data


@celery_app.task(queue='hope_features',
                 autoretry_for=(RecoverableServiceError, HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 50})
def get_uniprot_features(uniprot_blast_hit, report_id):
    _log.info("Getting uniprot features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    if uniprot_blast_hit is None:
        return

    features = UniprotFeatureProvider.get_features(uniprot_blast_hit['id'])
    source_sequence = UniprotSequenceProvider.get_sequence(
        uniprot_blast_hit['id'])

    _log.info("Found {} features in uniprot".format(len(features)))
    if len(features) == 0:
        return

    # Get sequences
    user_sequence = UserSequenceProvider.get_sequence(report_id)

    # Add features to database for source sequence
    Gateway.insert_features(features, 'uniprot', report_id)
    aligned_features = align_features(user_sequence, source_sequence, features)
    Gateway.insert_features(aligned_features, 'user', report_id)


@celery_app.task(queue='hope_features')
def get_dbnsfp_features(uniprot_blast_hit, report_id):

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    if uniprot_blast_hit is None:
        return

    _log.info(f"getting dbnsfp features for {uniprot_blast_hit['ac']}")

    features = DbnsfpFeatureProvider.get_features(uniprot_blast_hit['ac'])
    if len(features) == 0:
        return

    # Get sequences
    source_sequence = UniprotSequenceProvider.get_sequence(uniprot_blast_hit['ac'])
    user_sequence = UserSequenceProvider.get_sequence(report_id)

    # Add features to database for source sequence
    Gateway.insert_features(features, 'uniprot', report_id)
    aligned_features = align_features(user_sequence, source_sequence, features)
    Gateway.insert_features(aligned_features, 'user', report_id)



@celery_app.task(queue='hope_features',
                 autoretry_for=(RecoverableServiceError, HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 50})
def get_reprof_features(uniprot_blast_hit, report_id):
    _log.info("Getting reprof features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    if uniprot_blast_hit is None:
        return

    source_sequence = UniprotSequenceProvider.get_sequence(uniprot_blast_hit['id'])

    features = ReprofFeatureProvider.get_features(source_sequence)
    _log.info("Found {} features in reprof".format(len(features)))
    if len(features) == 0:
        return

    # Get sequences
    user_sequence = UserSequenceProvider.get_sequence(report_id)

    # Add features to database for source sequence
    Gateway.insert_features(features, 'uniprot', report_id)
    aligned_features = align_features(user_sequence, source_sequence, features)
    Gateway.insert_features(aligned_features, 'user', report_id)


@celery_app.task(queue='hope_pisa',
                 autoretry_for=(RecoverableServiceError, HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 5})
def get_pisa_features(pdb_blast_hit, report_id):
    _log.info("Getting pisa features")
    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    if pdb_blast_hit is None:
        _log.info("Pisa will be skipped because blast_hit is None")
        return
    try:
        report = storage.find_one('reports', {'_id': ObjectId(report_id)})
        if report['alphafold_hit'] is True:
            _log.info("Pisa will not be able to find features with AlphaFold id")
            return
    # To catch the KeyError that raises because if the blast hit is None, the storage
    # will not be updated with the alphafold_hit key. The error should not be able
    # to generate as the code should already end before that with the previous if statement
    except KeyError:
        _log.info("Error with PISA...")
        return

    features = PisaFeatureProvider.get_features(pdb_blast_hit['id'])
    # features = PisaFeatureProvider.get_features(whatif_code)
    _log.info("Found {} features in pisa".format(len(features)))
    if len(features) == 0:
        return

    # Get sequences
    user_sequence = UserSequenceProvider.get_sequence(report_id)
    source_sequence = WhatifSequenceProvider.get_sequence(pdb_blast_hit['id'])

    # Add features to database for source sequence
    # Gateway.insert_features(features, 'alphafold-human', report_id)
    Gateway.insert_features(features, 'pdb', report_id)
    aligned_features = align_features(user_sequence, source_sequence, features)
    Gateway.insert_features(aligned_features, 'user', report_id)


@celery_app.task(queue='hope_interpro', autoretry_for=(ReadTimeoutError,))
def get_interpro_features(report_id, user_sequence):
    _log.info("Getting interpro features")

    features = InterproFeatureProvider.get_features(user_sequence)
    _log.info("Found {} features in interpro".format(len(features)))
    if len(features) == 0:
        return

    # Add features to database for source sequence
    Gateway.insert_features(features, 'user', report_id)


@celery_app.task(queue='hope_features',
                 autoretry_for=(RecoverableServiceError, HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 50})
def get_esp_features(uniprot_blast_hit, report_id):
    _log.info("Getting ESP features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    if uniprot_blast_hit is None:
        return

    source_sequence = UniprotSequenceProvider.get_sequence(uniprot_blast_hit['id'])
    features = EspFeatureProvider.get_features(uniprot_blast_hit['ac'])

    _log.info("Found {} features in esp".format(len(features)))
    if len(features) == 0:
        return

    # Get sequences
    user_sequence = UserSequenceProvider.get_sequence(report_id)

    # Add features to database for source sequence
    Gateway.insert_features(features, 'uniprot', report_id)
    aligned_features = align_features(user_sequence, source_sequence, features)
    Gateway.insert_features(aligned_features, 'user', report_id)


@celery_app.task(queue='hope_features',
                 autoretry_for=(RecoverableServiceError, HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 5})
def get_hssp_features(structure_model_data, report_id):
    _log.info("Getting HSSP features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    _log.info("Getting hssp features for '{}'".format(structure_model_data))

    # Get the HSSP features using either the PDB id as input, or the model's
    # sequence. When the source is alphafold use the sequence.

    # Get sequence
    user_sequence = UserSequenceProvider.get_sequence(report_id)
    # if len(user_sequence) < 25:
    # This will not result in any hssp features
    #   return

    if structure_model_data is not None and structure_model_data.get_source() == 'pdb':
        source = 'pdb'
        source_sequence = structure_model_data.get_sequence()
        if len(source_sequence) <= 0:
            raise ValueError("Empty sequence returned by whatif for {}"
                             .format(structure_model_data))
        try:
            features = HsspFeatureProvider.get_features(
                'pdb_id', 'hssp_stockholm', structure_model_data.get_blast_id(),
                chain=structure_model_data.chain)

        except ServiceError:
            # for mkhssp, replace Selenocysteine by Cysteine and
            # Pyrrolysine by Lysine
            source_sequence = source_sequence.replace("U", "S").replace("O", "K")
            features = HsspFeatureProvider.get_features('sequence',
                                                        'hssp_stockholm',
                                                        source_sequence)

    elif structure_model_data is not None and structure_model_data.get_source() == 'alphafold-human':
        source = 'alphafold-human'
        source_sequence = structure_model_data.get_sequence()
        if len(source_sequence) <= 0:
            raise ValueError("Empty sequence returned by whatif for {}"
                             .format(structure_model_data))
        try:
            features = HsspFeatureProvider.get_features(
                'sequence', 'hssp_stockholm', source_sequence,
                chain=structure_model_data.chain)
        except ServiceError:
            # for mkhssp, replace Selenocysteine by Cysteine and
            # Pyrrolysine by Lysine
            source_sequence = source_sequence.replace("U", "S").replace("O", "K")
            features = HsspFeatureProvider.get_features('sequence',
                                                        'hssp_stockholm',
                                                        source_sequence)

    else:
        # for mkhssp, replace Selenocysteine by Cysteine and
        # Pyrrolysine by Lysine
        source_sequence = user_sequence.replace("U", "S").replace("O", "K")
        source = 'user'

        try:
            features = HsspFeatureProvider.get_features('sequence',
                                                        'hg_hssp',
                                                        source_sequence)
        except ServiceError:
            features = HsspFeatureProvider.get_features('sequence',
                                                        'hssp_stockholm',
                                                        source_sequence)
        except HopeTimeoutError:
            features = []

    _log.info("Found {} features in hssp".format(len(features)))
    if len(features) == 0 or len(source_sequence) == 0:
        return

    # Add features to database for source sequence
    Gateway.insert_features(features, source, report_id)
    aligned_features = align_features(user_sequence, source_sequence, features)
    Gateway.insert_features(aligned_features, 'user', report_id)


@celery_app.task(queue='hope_media',
                 autoretry_for=(RecoverableServiceError, HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 5})
def create_stills(structure_model_data, report_id, user_position, mutant):
    _log.info("Creating stills")

    assert len(mutant) == 1

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    if structure_model_data is None:
        return

    _log.debug('downloading stills pdb content for structure {}'.format(structure_model_data))

    pdb_content = structure_model_data.get_content()
    if len(pdb_content) <= 0:
        raise ValueError("empty content downloaded for {}".format(structure_model_data))

    # The yasara macro script requires the chain, residue number and insertion
    # code to uniquely identify a residue in a PDB file. In order to get these
    # values, the pdb/model sequence is aligned with the user sequence so the
    # user position can be found in the pdb/model sequence. The pdb file is
    # then parsed to find the record corresponding to that number.
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})

    user_sequence = report['sequence']
    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("position {} out of range 1-{}".format(user_position, len(user_sequence)))

    stmo_sequences = PdbSequenceProvider.get_sequences(pdb_content)
    if len(stmo_sequences) <= 0:
        raise ValueError("empty sequence for {}".format(structure_model_data))

    _log.debug("get aligned position for {} {} {}"
               .format(user_sequence, stmo_sequences, user_position))

    chain_id, aligned_position = get_aligned_position(user_sequence, stmo_sequences,
                                                      user_position)

    if aligned_position is None and 'best_blast_pdb' in report and 'hsps' in report['best_blast_pdb']:
        # we might be dealing with repeats, resort to the blast result:
        hsp = report['best_blast_pdb']['hsps'][0]
        offset = hsp['queryStart'] - 1
        user_fragment = hsp['queryAlignment'].replace('-', '')
        chain_id, aligned_position = get_aligned_position(user_fragment,
                                                          stmo_sequences,
                                                          user_position - offset)

    if aligned_position is None:
        _log.info("Position not found in model/structure." +
                  "Skipping image creation.")
        raise StructuralAlignmentError("Residue {} was not aligned to model/structure {}\n{}\n{}"
                                       .format(user_position, structure_model_data, user_sequence, stmo_sequences))

    mutant_code = AminoAcid.make_from_letter(mutant).code

    _log.info("Creating stills for '{} {}' at pos '{}' for mutant '{}'".format(
        structure_model_data, chain_id, aligned_position, mutant))

    try:
        image_files = imager.create_stills(pdb_content, chain_id, aligned_position,
                                           mutant_code)
    except ServiceError as e:
        _log.error("error creating stills: {}".format(e))
        if reports_problem_structure(e) and \
                not blacklist_has_entry(structure_model_data.get_blast_id()):
            blacklist_add_entry(structure_model_data.get_blast_id())

            _log.debug('recreating report {} after adding {} to blacklist'.format(report, structure_model_data))
            forget_structure_unless_user_submitted(report_id)
            raise RestartWorkflowError(str(e))

        raise e

    storage.update('reports', {'_id': report_id},
                   {'$set': {'stills': image_files}})


@celery_app.task(queue='hope_media',
                 autoretry_for=(RecoverableServiceError, HTTPError, RequestsConnectionError),
                 retry_kwargs={'max_retries': 5})
def create_movies(structure_model_data, report_id, user_position, mutant):
    _log.info("Creating movies")

    assert len(mutant) == 1

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    if structure_model_data is None:
        return

    _log.debug('downloading movies pdb content for structure {}'.format(structure_model_data))

    pdb_content = structure_model_data.get_content()
    if len(pdb_content) <= 0:
        raise ValueError("empty content downloaded for {}".format(structure_model_data))

    # The yasara macro script requires the chain, residue number and insertion
    # code to uniquely identify a residue in a PDB file. In order to get these
    # values, the pdb/model sequence is aligned with the user sequence so the
    # user position can be found in the pdb/model sequence. The pdb file is
    # then parsed to find the record corresponding to that number.
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})

    user_sequence = report['sequence']
    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("position {} out of range 1-{}".format(user_position, len(user_sequence)))

    stmo_sequences = PdbSequenceProvider.get_sequences(pdb_content)
    if len(stmo_sequences) <= 0:
        raise ValueError("empty sequence for {}".format(structure_model_data))

    chain_id, aligned_position = get_aligned_position(user_sequence, stmo_sequences,
                                                      user_position)

    if aligned_position is None and 'best_blast_pdb' in report and 'hsps' in report['best_blast_pdb']:
        # we might be dealing with repeats, resort to the blast result:
        hsp = report['best_blast_pdb']['hsps'][0]
        offset = hsp['queryStart'] - 1
        user_fragment = hsp['queryAlignment'].replace('-', '')
        chain_id, aligned_position = get_aligned_position(user_fragment,
                                                          stmo_sequences,
                                                          user_position - offset)

    if aligned_position is None:
        _log.info("Position not found in model/structure." +
                  "Skipping movie creation.")
        raise StructuralAlignmentError("Residue {} was not aligned to model/structure {}\n{}\n{}"
                                       .format(user_position, structure_model_data, user_sequence, stmo_sequences))

    # pdb_start_pos = pdb.get_pdb_residue_start_position(pdb_content)
    # adjusted_position = aligned_position - (pdb_start_pos - 1)
    mutant_code = AminoAcid.make_from_letter(mutant).code

    _log.info("Creating movies for '{} {}' at pos '{}' for mutant '{}'".format(
        structure_model_data, chain_id, aligned_position, mutant))

    try:
        image_files = imager.create_movies(pdb_content, chain_id, aligned_position,
                                           mutant_code)
    except ServiceError as e:
        _log.error("error creating movies: {}".format(e))
        if reports_problem_structure(e) and \
                not blacklist_has_entry(structure_model_data.get_blast_id()):
            blacklist_add_entry(structure_model_data.get_blast_id())

            _log.debug('recreating report {} after adding {} to blacklist'.format(report, structure_model_data))
            forget_structure_unless_user_submitted(report_id)
            raise RestartWorkflowError(str(e))
        raise e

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
        cleanup_report_files(report)

        sequences = storage.find('sequences', {'report_id': report['_id']})
        for sequence in sequences:
            storage.remove('features', {'sequence_id': sequence['_id']})
        storage.remove('sequences', {'report_id': report['_id']})

        storage.remove('reports', {'_id': report['_id']})

    _log.info("Removed {} old reports".format(len(reports)))


@celery_app.task
def restart_stale_reports():
    from hope.application import celery as celery_app

    reports = storage.find('reports', {
        'created_on': {
            '$lt': datetime.datetime.utcnow() - datetime.timedelta(days=2)
        }
    })

    _log.info("Checking the status of {} reports".format(len(reports)))

    active = inspect('active')

    # Check for jobs that have status STARTED, but no process.
    # (this operation is not atomic however)
    for report in reports:
        for task in report['tasks']:

            if 'id' not in task or task['id'] is None:
                continue

            result = celery_app.AsyncResult(task['id'])

            if result.status != 'STARTED':
                continue

            running_job = None
            if active is not None:
                for q in active:
                    for job in active[q]:
                        if job['id'] == task['id']:
                            running_job = job
                            break

            if running_job is None:
                _log.debug("recreating report {}, because of stale {}".format(report['_id'], task['name']))

                recreate_report(report)
                break
