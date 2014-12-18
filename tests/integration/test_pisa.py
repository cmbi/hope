import xml.etree.ElementTree as ET

from nose.tools import eq_, raises, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.pisa import PisaService
from hope.services.types import ServiceError


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_get_interfaces_single():
    from hope.default_settings import PISA_URL

    service = PisaService(PISA_URL)
    result = service.get_interfaces(['1crn'])

    root = ET.fromstring(result)
    pdb_entries = root.findall('./pdb_entry')

    eq_(len(pdb_entries), 1)


@with_setup(setup, teardown)
def test_get_interfaces_multiple():
    from hope.default_settings import PISA_URL

    service = PisaService(PISA_URL)
    result = service.get_interfaces(['1crn', '101m'])

    root = ET.fromstring(result)
    pdb_entries = root.findall('./pdb_entry')

    eq_(len(pdb_entries), 2)


@with_setup(setup, teardown)
def test_get_assemblies_xml_single():
    from hope.default_settings import PISA_URL

    service = PisaService(PISA_URL)
    result = service.get_assemblies_xml(['1crn'])

    root = ET.fromstring(result)
    pdb_entries = root.findall('./pdb_entry')

    eq_(len(pdb_entries), 1)


@with_setup(setup, teardown)
def test_get_assemblies_xml_multiple():
    from hope.default_settings import PISA_URL

    service = PisaService(PISA_URL)
    result = service.get_assemblies_xml(['1crn', '101m'])

    root = ET.fromstring(result)
    pdb_entries = root.findall('./pdb_entry')

    eq_(len(pdb_entries), 2)


@with_setup(setup, teardown)
def test_get_assembly_pdb():
    from hope.default_settings import PISA_URL

    service = PisaService(PISA_URL)
    result = service.get_assembly_pdb('3gcb', 1, 1)

    assert 'ATOM' in result


@raises(ServiceError)
@with_setup(setup, teardown)
def test_get_assembly_pdb_out_of_range():
    from hope.default_settings import PISA_URL

    service = PisaService(PISA_URL)
    service.get_assembly_pdb('1crn', 1, 1)
