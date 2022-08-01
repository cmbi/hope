import logging

from nose.tools import with_setup, ok_
from bson.objectid import ObjectId

from hope.domain.factory import make_sequence
from hope.domain.aligner import align_features
from hope.domain.features.providers.xssp import HsspFeatureProvider
from hope.services.xssp import xssp
from hope.services.ebi import emboss_needle
from hope.storage import Gateway, storage
from hope import settings
from hope.services.helpers.cache import cache_manager
from hope.models.job import JobFactory
from hope.frontend.report.models import Sequence
from hope.report.factories.conservation_section_factory import ConservationSectionFactory
from hope.controllers.report import create_report
from hope.frontend.report.models import Report


_log = logging.getLogger(__name__)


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
def test_cxa8_201():

    sequence = "MGDWSFLGNILEEVNEHSTVIGRVWLTVLFIFRILILGTAAEFVWGDEQSDFVCNTQQPGCENVCYDEAFPISHIRLWVLQIIFVSTPSLMYVGHAVHYVRMEEKRKSREAEELGQQAGTNGGPDQGSVKKSSGSKGTKKFRLEGTLLRTYICHIIFKTLFEVGFIVGHYFLYGFRILPLYRCSRWPCPNVVDCFVSRPTEKTIFILFMLSVASVSLFLNVMELGHLGLKGIRSALKRPVEQPLGEIPEKSLHSIAVSSIQKAKGYQLLEEEKIVSHYFPLTEVGMVETSPLPAKPFNQFEEKISTGPLGDLSRGYQETLPSYAQVGAQEVEGEGPPAEEGAEPEVGEKKEEAERLTTEEQEKVAVPEGEKVETPGVDKEGEKEEPQSEKVSKQGLPAEKTPSLCPELTTDDARPLSRLSKASSRARSDDLTV"
    pos = 201
    mut = 'K'

    report_id = create_report(sequence, pos, mut, '6MHY', None, None, '0.0.0.0')

    ok_(storage.find_one('reports', {'_id': report_id}) is not None)

    features = HsspFeatureProvider.get_features('sequence', 'hg_hssp', sequence)

    ok_(any([feature['type_'] == 'PROFILE_HSSP' and feature['position'] == pos and feature['mutant'] == 'E' and feature["score"] == 100 for feature in features]))

    aligned_features = align_features(sequence, sequence, features)
    Gateway.insert_features(aligned_features, 'user', report_id)

    report = Report(report_id)
    job = JobFactory.make_job(report, sequence, pos, mut, None, None, None, [])

    cf = ConservationSectionFactory(job)
    section = cf.make_section()

    ok_(any([any(["100%" in t.text for t in p.elements]) for p in section.elements]))
