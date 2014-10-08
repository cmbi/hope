from mock import patch
from nose.tools import eq_, raises

from hope.services.types import ServiceError, TimeoutError
from hope.services.mrs import MrsBlastService


@patch('hope.services.mrs.soap.run')
def test_mrs_blast(mock_soap_run):
    mock_soap_run.side_effect = ["12345",
                                 "finished",
                                 [{'sequenceId': 'A',
                                   'hsps': [{'queryStart': 1,
                                             'bitScore': 105.0,
                                             'positive': 46,
                                             'subjectStart': 1,
                                             'subjectLength': 46,
                                             'score': 262,
                                             'gaps': 0,
                                             'expect': 4.225097839685248e-23,
                                             'subjectAlignment': "AMELK",
                                             'queryAlignment': "AMELK",
                                             'identity': 46,
                                             'midline': "AMELK"}],
                                   'id': '1CRN',
                                   'title': 'this is the title'}]]

    mrs_blast_service = MrsBlastService("http://blast/wsdl")
    blast_result = mrs_blast_service.blast("AMELK", "pdb")

    eq_(len(blast_result), 1)


@patch('hope.services.mrs.soap.run')
@patch('time.sleep')
def test_mrs_blast_sleep(mock_sleep, mock_soap_run):
    mock_soap_run.side_effect = ["12345",
                                 "running",
                                 "finished",
                                 [{'sequenceId': 'A',
                                   'hsps': [{'queryStart': 1,
                                             'bitScore': 105.0,
                                             'positive': 46,
                                             'subjectStart': 1,
                                             'subjectLength': 46,
                                             'score': 262,
                                             'gaps': 0,
                                             'expect': 4.225097839685248e-23,
                                             'subjectAlignment': "AMELK",
                                             'queryAlignment': "AMELK",
                                             'identity': 46,
                                             'midline': "AMELK"}],
                                   'id': '1CRN',
                                   'title': 'this is the title'}]]

    mrs_blast_service = MrsBlastService("http://blast/wsdl")
    blast_result = mrs_blast_service.blast("AMELK", "pdb")

    eq_(len(blast_result), 1)
    mock_sleep.assert_called_once_with(10)


@raises(ServiceError)
@patch('hope.services.mrs.soap.run')
def test_mrs_blast_status_error(mock_soap_run):
    mock_soap_run.side_effect = ["12345", "error", "error message"]

    mrs_blast_service = MrsBlastService("http://blast/wsdl")
    mrs_blast_service.blast("AMELK", "pdb")
