import logging
import time

from celery import current_app as celery_app

from hope.domain.utils import get_aa_code_for_letter, get_aa_letter_for_code
from hope.domain.method import (is_swissprot_good_enough,
                                select_best_pdb, select_best_swissprot,
                                select_best_uniprot,
                                select_best_swissprot_uniprot)
from hope.domain import imager, modeler
from hope.domain.features.providers.esp import EspFeatureProvider
from hope.domain.features.providers.interpro import InterproFeatureProvider
from hope.domain.features.providers.pisa import PisaFeatureProvider
from hope.domain.features.providers.uniprot import UniprotFeatureProvider
from hope.domain.features.providers.whatif import WhatifFeatureProvider
from hope.domain.features.providers.xssp import HsspFeatureProvider
from hope.domain.features.providers.reprof import ReprofFeatureProvider
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.services.mrs import mrs_blast
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


@celery_app.task
def blast_pdb(sequence, position):
    """
    Blast the PDB with the given sequence and choose the the best PDB from the
    results.

    :param sequence: The protein sequence to blast;
    :param position: The position within sequence of the mutation;
    :return: A single blast hit that has been chosen as the best.
    """
    _log.info("Blasting PDB")
    results = mrs_blast.blast(sequence, "pdb")
    best = select_best_pdb(results['hits'], position)
    _log.info("Best PDB is '{}'".format(best['id'] if best else None))
    return best


@celery_app.task
def blast_swissprot_uniprot(sequence, position):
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
    return best


@celery_app.task
def gather_user_data(sequence):
    print "begin gather_user_data"
    print "seq='{}'".format(sequence)
    time.sleep(5)
    print "end gather_user_data"
    return "user_data"


@celery_app.task
def gather_structure_model_data(pdb_blast_hit, sequence, position):
    _log.info("Gathering structure or model data")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    assert pdb_blast_hit['hit_type'] in ['STRUCTURE', 'TEMPLATE']

    # If the pdb hit is a template, first build the model based on the template,
    # then gather structure features.
    ac_code = pdb_blast_hit['id']
    if pdb_blast_hit['hit_type'] == 'TEMPLATE':
        target_seq = sequence
        target_identity = pdb_blast_hit['hsps'][0]['identity']
        ac_code = modeler.from_sequence(target_seq, position, target_identity)
    assert ac_code is not None

    provider = WhatifFeatureProvider()
    features = provider.get_features(ac_code)

    _log.info("Found {} features in whatif".format(len(features)))

    # TODO: Do something with the features.

    return ac_code


@celery_app.task
def gather_uniprot_data(uniprot_blast_hit):
    _log.info("Gathering uniprot features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]

    provider = UniprotFeatureProvider()
    features = provider.get_features(uniprot_blast_hit['id'])

    _log.info("Found {} features in uniprot".format(len(features)))

    # TODO: Do something with the features.

    return "uniprot_data"


@celery_app.task
def gather_das_data(uniprot_blast_hit):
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

    # TODO: Do something with the features.

    return "das_data"


@celery_app.task
def gather_pisa_data(pdb_blast_hit):
    _log.info("Gathering pisa features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299
    if isinstance(pdb_blast_hit, list):
        pdb_blast_hit = pdb_blast_hit[0]

    provider = PisaFeatureProvider()
    features = provider.get_features(pdb_blast_hit['id'])

    _log.info("Found {} features in pisa".format(len(features)))

    # TODO: Do something with the features.

    return "pisa_data"


@celery_app.task
def gather_interpro_data(sequence):
    _log.info("Gathering interpro features")

    provider = InterproFeatureProvider()
    features = provider.get_features(sequence)

    _log.info("Found {} features in interpro".format(len(features)))

    # TODO: Do something with the features.

    return "interpro_data"


@celery_app.task
def gather_esp_data(uniprot_blast_hit):
    _log.info("Gathering esp features")

    # workaround celery bug
    # XXX: See: https://github.com/celery/celery/issues/2299

    if isinstance(uniprot_blast_hit, list):
        uniprot_blast_hit = uniprot_blast_hit[0]
    provider = EspFeatureProvider()
    features = provider.get_features(uniprot_blast_hit['id'])

    _log.info("Found {} features in esp".format(len(features)))

    # TODO: Do something with the features.

    return "esp_data"


@celery_app.task
def gather_hssp_data(structure_model_code):
    _log.info("Gathering hssp features for '{}'".format(structure_model_code))

    # Return either the model sequence or pdb_hit sequence as it's needed by
    # hssp.
    sequence = whatif.call('PDB_sequence', structure_model_code)
    sequence = ''.join([get_aa_letter_for_code(r['residue']['type'])
                        for r in sequence])

    provider = HsspFeatureProvider()
    features = provider.get_features(sequence)

    _log.info("Found {} features in hssp".format(len(features)))

    # TODO: Do something with the features.

    return "hssp_data"


@celery_app.task
def create_stills(structure_model_code, position, mutant):
    assert len(mutant) == 1

    _log.info("Creating stills for '{}' at pos '{}' for mutant '{}'".format(
        structure_model_code, position, mutant))

    pdb_content = whatif.call('DownloadPDB', structure_model_code)
    mutant_code = get_aa_code_for_letter(mutant)

    image_files = imager.create_stills(pdb_content, position, mutant_code)

    # TODO: Do something with the image files

    return "images"


@celery_app.task
def create_movies(structure_model_code, position, mutant):
    assert len(mutant) == 1

    _log.info("Creating movies for '{}' at pos '{}' for mutant '{}'".format(
        structure_model_code, position, mutant))

    pdb_content = whatif.call('DownloadPDB', structure_model_code)
    mutant_code = get_aa_code_for_letter(mutant)

    image_files = imager.create_stills(pdb_content, position, mutant_code)

    # TODO: Do something with the image files

    return "movies"
