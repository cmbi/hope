from nose.tools import ok_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.domain.features.providers.interpro import InterproFeatureProvider

from hope.default_settings import INTERPRO_URL, GO_URL
from hope.services.interpro import interpro
from hope.services.ebi import go

interpro.url = INTERPRO_URL
go.url = GO_URL

def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_go_terms():
    sequence = ("MGARASVLSGGELDRWEKIRLRPGGKKKYKLKHIVWASRELERFAVNPGLLETSEGCRQ" +
    "ILGQLQPSLQTGSEELRSLYNTVATLYCVHQRIEIKDTKEALDKIEEEQNKSKKKAQQAAADTGHSNQVS" +
    "QNYPIVQNIQGQMVHQAISPRTLNAWVKVVEEKAFSPEVIPMFSALSEGATPQDLNTMLNTVGGHQAAMQ" +
    "MLKETINEEAAEWDRVHPVHAGPIAPGQMREPRGSDIAGTTSTLQEQIGWMTNNPPIPVGEIYKRWIILG" +
    "LNKIVRMYSPTSILDIRQGPKEPFRDYVDRFYKTLRAEQASQEVKNWMTETLLVQNANPDCKTILKALGP" +
    "AATLEEMMTACQGVGGPGHKARVLAEAMSQVTNSATIMMQRGNFRNQRKIVKCFNCGKEGHT")

    for feature in InterproFeatureProvider.get_features(sequence):
        if feature['go_terms']:
            for go_term in feature['go_terms']:
                ok_('name' in go_term)
