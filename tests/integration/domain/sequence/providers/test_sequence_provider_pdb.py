from nose.tools import ok_, eq_, with_setup

from hope.settings import WHATIF_URL
from hope.domain.sequence.providers.pdb import PdbSequenceProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif

def setup():
    cm.disable()
    whatif.url = WHATIF_URL


def teardown():
    cm.enable()


@with_setup(setup, teardown)
def test_get_sequence():
    pdb_data = whatif.call('DownloadPDB', '1IG7')
    sequence = PdbSequenceProvider.get_sequence(pdb_data)
    eq_(sequence, "RKPRTPFTTAQLLALERKFRQKQYLSIAERAEFSSSLSLTETQVKIWFQNRRAKAKRL")


@with_setup(setup, teardown)
def test_get_sequences():
    pdb_data = whatif.call('DownloadPDB', '3POS')
    sequences = PdbSequenceProvider.get_sequences(pdb_data)
    eq_(len(sequences), 3)

    pdb_data = whatif.call('DownloadPDB', '2OTK')
    sequences = PdbSequenceProvider.get_sequences(pdb_data)
    ok_(len(sequences['F']) < 50)

    pdb_data = whatif.call('DownloadPDB', '4WVP')
    sequences = PdbSequenceProvider.get_sequences(pdb_data)
    eq_(sequences, {'E': "IVGGRRARPHAWPFMVSLQLRGGHFCGATLIAPNFVMSAAHCVANVNVRAVRVVLGAHNLSRREPTRQVFAVQRIFENGYDPVNLLNDIVILQLNGSATINANVQVAQLPAQGRRLGNGVQCLAMGWGLLGRNRGIASVLQELNVTVVTSLCRRSNVCTLVRGRQAGVCFGDSGSPLVCNGLIHGIASFVRGGCASGLYPDAFAPVAQFVNWIDSIIQ",
                    'I': "XXX"})
    pdb_data = whatif.call('DownloadPDB', '1BNI')
    sequences = PdbSequenceProvider.get_sequences(pdb_data)
    eq_(sequences['A'], "VINTFDGVADYLQTYHKLPDNYITKSEAQALGWVASKGNLADVAPGKSIGGDIFSNREGKLPGKSGRTWREADINYTSGFRNSDRILYSSDWLIYKTTDHYQTFTKIR")
