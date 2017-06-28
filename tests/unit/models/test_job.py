from unittest.mock import create_autospec, Mock, patch, PropertyMock

from nose.tools import eq_

from hope.frontend.report.models import Report, Sequence
from hope.models.job import JobFactory


@patch('hope.models.job.storage')
def test_job_factory_make_job_no_structure_nor_model(mock_storage):
    mock_sequence = create_autospec(Sequence)
    type(mock_sequence).id = PropertyMock(return_value=b'foo-bar-quux')
    mock_report = create_autospec(Report)
    mock_report.get_sequence = Mock(return_value=mock_sequence)

    seq = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    pos = 10
    mutant = 'G'
    structure = None
    model = None
    blast_su = { 'id': '12345' }
    statuses = {}
    job = JobFactory.make_job(mock_report, seq, pos, mutant, structure, model,
                              blast_su, statuses)

    eq_(job.get_structure(), None)
    eq_(job.get_model(), None)
