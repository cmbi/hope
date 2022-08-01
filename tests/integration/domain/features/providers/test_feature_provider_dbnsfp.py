from nose.tools import with_setup

from hope.domain.features.providers.dbnsfp import DbnsfpFeatureProvider
from hope.services.dbnsfp import dbnsfp
from hope import settings


def setup():
    dbnsfp.hdf5_path = settings.DBNSFP_PATH

def teardown():
    pass


@with_setup(setup, teardown)
def test_Q9H9S3_99F():

    features = DbnsfpFeatureProvider.get_features('Q9H9S3')

    assert any([feature['position'] == 99 and
                feature['mutant'] == 'F' and
                feature['score'] == 0.257 for feature in features])
