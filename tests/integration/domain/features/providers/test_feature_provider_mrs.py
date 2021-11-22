import logging

from nose.tools import with_setup, ok_
from bson.objectid import ObjectId

from hope.domain.factory import make_sequence
from hope.domain.aligner import align_features
from hope.domain.features.providers.xssp import HsspFeatureProvider
from hope.services.ebi import emboss_needle
from hope.storage import Gateway, storage
from hope import settings
from hope.services.helpers.cache import cache_manager
from hope.models.job import JobFactory
from hope.frontend.report.models import Sequence
from hope.report.factories.conservation_section_factory import ConservationSectionFactory
from hope.controllers.report import create_report
from hope.frontend.report.models import Report
from hope.tasks import blast_pdb


def setup():
    from hope.application import app, celery

    cache_manager.disable()

    storage.db_name = 'test'
    storage.connect()


def teardown():
    cache_manager.enable()

    storage.remove('reports')
    storage.remove('sequences')
    storage.remove('features')


@with_setup(setup, teardown)
def test_structure_for_lysc():

    sequence = "MKALIVLGLVLLSVTVQGKVFERCELARTLKRLGMDGYRGISLANWMCLAKWESGYNTRATNYNAGDRSTDYGIFQINSRYWCNDGKTPGAVNACHLSCSALLQDNIADAVACAKRVVRDPQGIRAWVAWRNRCQNRDVRQYVQGCGV"
    pos = 54
    mut = "C"

    report_id = create_report(sequence, pos, mut, None, None, None)

    best_pdb = blast_pdb(report_id, sequence, pos)

    assert best_pdb is not None, "no pdb hit for lysc"
