from hope.domain.mmcif import parse_mmcif


def test_parse_5z3g():
    mmcif = parse_mmcif(open("tests/unit/data/5z3g.cif", 'rt').read())
