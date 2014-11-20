import logging

from celery import current_app as celery_app

from hope.domain.utils import get_aa_code_for_letter
from hope.domain.method import (is_swissprot_good_enough,
                                select_best_pdb, select_best_swissprot,
                                select_best_uniprot,
                                select_best_swissprot_uniprot)
from hope.domain import imager, modeler
from hope.domain.aligner import align_features
from hope.domain.features.providers.esp import EspFeatureProvider
from hope.domain.features.providers.interpro import InterproFeatureProvider
from hope.domain.features.providers.pisa import PisaFeatureProvider
from hope.domain.features.providers.uniprot import UniprotFeatureProvider
from hope.domain.features.providers.whatif import WhatifFeatureProvider
from hope.domain.features.providers.xssp import HsspFeatureProvider
from hope.domain.features.providers.reprof import ReprofFeatureProvider
from hope.domain.sequence.providers.mrs import MrsSequenceProvider
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.sequence.providers.user import UserSequenceProvider
from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
from hope.services.mrs import mrs_blast
from hope.services.whatif import whatif
from hope.storage import Gateway, storage


_log = logging.getLogger(__name__)


@celery_app.task
def blast_pdb(report_id, sequence, position):
    """
    Blast the PDB with the given sequence and choose the the best PDB from the
    results.

    :param sequence: The protein sequence to blast;
    :param position: The position within sequence of the mutation;
    :return: A single blast hit that has been chosen as the best.
    """
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update('reports', {'_id': report_id},
                   {'$push': {'celery_ids': (blast_pdb.request.id,
                                             'blast_pdb')}})

    _log.info("Blasting PDB")
    results = mrs_blast.blast(sequence, "pdb")
    best = select_best_pdb(results['hits'], position)
    _log.info("Best PDB is '{}'".format(best['id'] if best else None))

    # Add sequence to database
    Gateway.insert_sequence(best['id'], 'pdb', report_id)

    # Add best pdb hit to database
    storage.update('reports', {'_id': report_id},
                   {'$set': {'best_blast_pdb': best}})

    return best


@celery_app.task
def blast_swissprot_uniprot(report_id, sequence, position):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (blast_swissprot_uniprot.request.id,
                                  'blast_swissprot_uniprot')}})

    _log.info("Blasting swissprot")
    results = mrs_blast.blast(sequence, "sprot")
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

    # Add sequence to database
    Gateway.insert_sequence(best['id'], 'uniprot', report_id)

    # Add best pdb hit to database
    storage.update('reports', {'_id': report_id},
                   {'$set': {'best_blast_su': best}})

    return best


@celery_app.task
def gather_structure_model_data(pdb_blast_hit, report_id, sequence, position):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (gather_structure_model_data.request.id,
                                  'gather_structure_model_data')}})

    _log.info("Gathering structure or model data")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    assert pdb_blast_hit['hit_type'] in ['STRUCTURE', 'TEMPLATE']

    # If the pdb hit is a template, first build the model based on the template,
    # then gather structure features.
    ac_code = pdb_blast_hit['id']
    source = 'pdb'
    if pdb_blast_hit['hit_type'] == 'TEMPLATE':
        target_seq = sequence
        target_identity = pdb_blast_hit['hsps'][0]['identity']
        ac_code = modeler.from_sequence(target_seq, position, target_identity)
        # Add sequence to database
        source = 'yasara'
        Gateway.insert_sequence(ac_code, source, report_id)
    assert ac_code is not None

    provider = WhatifFeatureProvider()
    features = provider.get_features(ac_code)

    _log.info("Found {} features in whatif".format(len(features)))

    if source == 'yasara':
        seq_provider = WhatifSequenceProvider()
    else:
        seq_provider = MrsSequenceProvider()
    source_sequence = seq_provider.get_sequence(ac_code)

    # Add features to database for source sequence
    # TODO: Mapper to convert between dict and namedlist type, or replace
    #       namedlist with a dict subclass?
    Gateway.insert_features([f._asdict() for f in features], source, report_id)
    aligned_features = align_features(sequence, source_sequence, features)
    Gateway.insert_features([f._asdict() for f in aligned_features], 'user',
                            report_id)
    return ac_code, source


@celery_app.task
def gather_uniprot_data(uniprot_blast_hit, report_id):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (gather_uniprot_data.request.id,
                                  'gather_uniprot_data')}})

    _log.info("Gathering uniprot features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    provider = UniprotFeatureProvider()
    features = provider.get_features(uniprot_blast_hit['id'])

    _log.info("Found {} features in uniprot".format(len(features)))

    # Get sequences
    user_seq_provider = UserSequenceProvider()
    sequence = user_seq_provider.get_sequence(report_id)
    source_seq_provider = UniprotSequenceProvider()
    source_sequence = source_seq_provider.get_sequence(uniprot_blast_hit['id'])

    # Add features to database for source sequence
    # TODO: Mapper to convert between dict and namedlist type, or replace
    #       namedlist with a dict subclass?
    Gateway.insert_features([f._asdict() for f in features], 'uniprot',
                            report_id)
    aligned_features = align_features(sequence, source_sequence, features)
    Gateway.insert_features([f._asdict() for f in aligned_features], 'user',
                            report_id)


@celery_app.task
def gather_das_data(uniprot_blast_hit, report_id):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (gather_das_data.request.id,
                                  'gather_das_data')}})

    _log.info("Gathering reprof features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    sq_provider = UniprotSequenceProvider()
    sequence = sq_provider.get_sequence(uniprot_blast_hit['id'])

    ft_provider = ReprofFeatureProvider()
    features = ft_provider.get_features(sequence)

    _log.info("Found {} features in reprof".format(len(features)))

    # Get sequences
    user_seq_provider = UserSequenceProvider()
    sequence = user_seq_provider.get_sequence(report_id)
    source_seq_provider = UniprotSequenceProvider()
    source_sequence = source_seq_provider.get_sequence(uniprot_blast_hit['id'])

    # Add features to database for source sequence
    # TODO: Mapper to convert between dict and namedlist type, or replace
    #       namedlist with a dict subclass?
    Gateway.insert_features([f._asdict() for f in features], 'uniprot',
                            report_id)
    aligned_features = align_features(sequence, source_sequence, features)
    Gateway.insert_features([f._asdict() for f in aligned_features], 'user',
                            report_id)


@celery_app.task
def gather_pisa_data(pdb_blast_hit, report_id):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (gather_pisa_data.request.id,
                                  'gather_pisa_data')}})

    _log.info("Gathering pisa features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    provider = PisaFeatureProvider()
    features = provider.get_features(pdb_blast_hit['id'])

    _log.info("Found {} features in pisa".format(len(features)))

    # Get sequences
    user_seq_provider = UserSequenceProvider()
    sequence = user_seq_provider.get_sequence(report_id)
    source_seq_provider = MrsSequenceProvider()
    source_sequence = source_seq_provider.get_sequence(pdb_blast_hit['id'])

    # Add features to database for source sequence
    # TODO: Mapper to convert between dict and namedlist type, or replace
    #       namedlist with a dict subclass?
    Gateway.insert_features([f._asdict() for f in features], 'pdb', report_id)
    aligned_features = align_features(sequence, source_sequence, features)
    Gateway.insert_features([f._asdict() for f in aligned_features], 'user',
                            report_id)


@celery_app.task
def gather_interpro_data(report_id, sequence):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (gather_interpro_data.request.id,
                                  'gather_interpro_data')}})

    _log.info("Gathering interpro features")

    provider = InterproFeatureProvider()
    features = provider.get_features(sequence)

    _log.info("Found {} features in interpro".format(len(features)))

    # Add features to database for source sequence
    # TODO: Mapper to convert between dict and namedlist type, or replace
    #       namedlist with a dict subclass?
    Gateway.insert_features([f._asdict() for f in features], 'user', report_id)


@celery_app.task
def gather_esp_data(uniprot_blast_hit, report_id):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (gather_esp_data.request.id,
                                  'gather_esp_data')}})

    _log.info("Gathering esp features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]
    provider = EspFeatureProvider()
    features = provider.get_features(uniprot_blast_hit['id'])

    _log.info("Found {} features in esp".format(len(features)))

    # Get sequences
    user_seq_provider = UserSequenceProvider()
    sequence = user_seq_provider.get_sequence(report_id)
    source_seq_provider = UniprotSequenceProvider()
    source_sequence = source_seq_provider.get_sequence(uniprot_blast_hit['id'])

    # Add features to database for source sequence
    # TODO: Mapper to convert between dict and namedlist type, or replace
    #       namedlist with a dict subclass?
    Gateway.insert_features([f._asdict() for f in features], 'uniprot',
                            report_id)
    aligned_features = align_features(sequence, source_sequence, features)
    Gateway.insert_features([f._asdict() for f in aligned_features], 'user',
                            report_id)


@celery_app.task
def gather_hssp_data(structure_model_data, report_id):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (gather_hssp_data.request.id,
                                  'gather_hssp_data')}})

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    _log.info("Gathering hssp features for '{}'".format(structure_model_data))

    # Return either the model sequence or pdb_hit sequence as it's needed by
    # hssp.
    whatif_sequence_provider = WhatifSequenceProvider()
    sequence = whatif_sequence_provider.get_sequence(structure_model_data[0])

    provider = HsspFeatureProvider()
    features = provider.get_features(sequence)

    _log.info("Found {} features in hssp".format(len(features)))

    # Get sequences
    user_seq_provider = UserSequenceProvider()
    user_sequence = user_seq_provider.get_sequence(report_id)

    # Add features to database for source sequence
    # TODO: Mapper to convert between dict and namedlist type, or replace
    #       namedlist with a dict subclass?
    Gateway.insert_features([f._asdict() for f in features],
                            structure_model_data[1], report_id)
    aligned_features = align_features(user_sequence, sequence, features)
    Gateway.insert_features([f._asdict() for f in aligned_features], 'user',
                            report_id)


@celery_app.task
def create_stills(structure_model_data, report_id, position, mutant):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (create_stills.request.id,
                                  'create_stills')}})

    assert len(mutant) == 1

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    _log.info("Creating stills for '{}' at pos '{}' for mutant '{}'".format(
              structure_model_data[0], position, mutant))

    pdb_content = whatif.call('DownloadPDB', structure_model_data[0])
    mutant_code = get_aa_code_for_letter(mutant)

    image_files = imager.create_stills(pdb_content, position, mutant_code)
    storage.update('reports', {'_id': report_id},
                   {'$set': {'stills': image_files}})


@celery_app.task
def create_movies(structure_model_data, report_id, position, mutant):
    # XXX: Put the task id in the database so the status can be retrieved later
    # This is a workaround for a bug in celery. See report.py.
    storage.update(
        'reports', {'_id': report_id},
        {'$push': {'celery_ids': (create_movies.request.id,
                                  'create_movies')}})

    assert len(mutant) == 1

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(structure_model_data, list):
        structure_model_data = structure_model_data[0]

    _log.info("Creating movies for '{}' at pos '{}' for mutant '{}'".format(
              structure_model_data[0], position, mutant))

    pdb_content = whatif.call('DownloadPDB', structure_model_data[0])
    mutant_code = get_aa_code_for_letter(mutant)

    image_files = imager.create_movies(pdb_content, position, mutant_code)
    storage.update('reports', {'_id': report_id},
                   {'$set': {'movies': image_files}})
