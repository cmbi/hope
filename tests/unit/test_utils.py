from nose.tools import eq_

from hope.domain.models import (_AMINO_ACIDS, get_aa_code_for_letter,
                                get_aa_letter_for_code)


def test_get_aa_code_from_letter():
    map(lambda aa: eq_(get_aa_code_for_letter(aa.letter), aa.code),
        _AMINO_ACIDS)


def test_get_aa_letter_from_code():
    map(lambda aa: eq_(get_aa_letter_for_code(aa.code), aa.letter),
        _AMINO_ACIDS)


def test_get_aa_letter_from_code_rare():
    eq_(get_aa_letter_for_code('TPO'), 'X')
