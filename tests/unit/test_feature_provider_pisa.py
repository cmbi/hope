from unittest.mock import patch

from nose.tools import eq_

from hope.domain.features.providers.pisa import PisaFeatureProvider


@patch('hope.domain.features.providers.pisa.pisa')
def test_get_chain_transformations(mock_pisa):
    test_data = """<pisa_multimers>
        <status>Ok</status>
          <pdb_entry>
            <pdb_code>1sar</pdb_code>
            <status>Ok</status>
            <total_asm>1</total_asm>
            <all_chains_at_identity>No</all_chains_at_identity>
            <asm_set>
              <ser_no>1</ser_no>
              <all_chains_at_identity>No</all_chains_at_identity>
              <assembly>
                <id>1</id>
                <size>3</size>
                <mmsize>2</mmsize>
                <score>
                  This assembly falls into a grey region of complex formation
                  criteria. It may or may not be stable in solution.
                </score>
                <diss_energy>-0.21869122087</diss_energy>
                <asa>10373.499628</asa>
                <bsa>906.61193775</bsa>
                <entropy>10.384542468</entropy>
                <diss_area>364.56098949</diss_area>
                <int_energy>-21.51010489</int_energy>
                <n_uc>4</n_uc>
                <n_diss>2</n_diss>
                <symNumber>1</symNumber>
                <R350>0</R350>
                <formula>A2a</formula>
                <composition>AB[SO4]</composition>
                <molecule>
                  <chain_id>A</chain_id>
                  <rxx>1</rxx><rxy>0</rxy><rxz>0</rxz><tx>0</tx><ryx>0</ryx>
                  <ryy>1</ryy><ryz>0</ryz><ty>0</ty><rzx>0</rzx><rzy>0</rzy>
                  <rzz>1</rzz><tz>0</tz><rxx-f>1</rxx-f><rxy-f>0</rxy-f>
                  <rxz-f>0</rxz-f><tx-f>0</tx-f><ryx-f>0</ryx-f><ryy-f>1</ryy-f>
                  <ryz-f>0</ryz-f><ty-f>0</ty-f><rzx-f>0</rzx-f><rzy-f>0</rzy-f>
                  <rzz-f>1</rzz-f><tz-f>0</tz-f>
                  <symId>1_555</symId>
                </molecule>
                <molecule>
                  <chain_id>[SO4]A:97</chain_id>
                  <rxx>1</rxx><rxy>0</rxy><rxz>0</rxz><tx>0</tx><ryx>0</ryx>
                  <ryy>1</ryy><ryz>0</ryz><ty>0</ty><rzx>0</rzx><rzy>0</rzy>
                  <rzz>1</rzz><tz>0</tz><rxx-f>1</rxx-f><rxy-f>0</rxy-f>
                  <rxz-f>0</rxz-f><tx-f>0</tx-f><ryx-f>0</ryx-f><ryy-f>1</ryy-f>
                  <ryz-f>0</ryz-f><ty-f>0</ty-f><rzx-f>0</rzx-f><rzy-f>0</rzy-f>
                  <rzz-f>1</rzz-f><tz-f>0</tz-f>
                  <symId>1_555</symId>
                </molecule>
                <molecule>
                  <chain_id>B</chain_id>
                  <rxx>1</rxx><rxy>0</rxy><rxz>0</rxz><tx>32.45</tx><ryx>0</ryx>
                  <ryy>-1</ryy><ryz>0</ryz><ty>39.16</ty><rzx>0</rzx>
                  <rzy>0</rzy><rzz>-1</rzz><tz>38.79</tz><rxx-f>1</rxx-f>
                  <rxy-f>0</rxy-f><rxz-f>0</rxz-f><tx-f>0.5</tx-f>
                  <ryx-f>0</ryx-f><ryy-f>-1</ryy-f><ryz-f>0</ryz-f>
                  <ty-f>0.5</ty-f><rzx-f>0</rzx-f><rzy-f>0</rzy-f>
                  <rzz-f>-1</rzz-f><tz-f>1</tz-f>
                  <symId>4_556</symId>
                </molecule>
                <interfaces>
                  <interface><id>1</id><nocc>0</nocc><diss>0</diss></interface>
                  <interface><id>2</id><nocc>0</nocc><diss>0</diss></interface>
                  <interface><id>3</id><nocc>1</nocc><diss>1</diss></interface>
                  <interface><id>4</id><nocc>0</nocc><diss>0</diss></interface>
                  <interface><id>5</id><nocc>0</nocc><diss>0</diss></interface>
                  <interface><id>6</id><nocc>0</nocc><diss>0</diss></interface>
                  <interface><id>7</id><nocc>0</nocc><diss>0</diss></interface>
                  <interface><id>8</id><nocc>1</nocc><diss>0</diss></interface>
                  <interface><id>9</id><nocc>1</nocc><diss>1</diss></interface>
                  <interface><id>10</id><nocc>0</nocc><diss>0</diss></interface>
                  <interface><id>11</id><nocc>0</nocc><diss>0</diss></interface>
                </interfaces>
              </assembly>
            </asm_set>
          </pdb_entry>
        </pisa_multimers>
        """
    mock_pisa.get_assemblies_xml.return_value = test_data

    cts, ias = PisaFeatureProvider._get_chain_transformations('1sar', 1, 1)

    eq_(len(cts), 3)
    eq_(len(ias), 0)
    eq_(cts[0].chain_id, 'A')
    eq_(cts[0].rxx, 1)
    eq_(cts[0].rxy, 0)
    eq_(cts[0].rxz, 0)
    eq_(cts[0].tx, 0)
    eq_(cts[0].ryx, 0)
    eq_(cts[0].ryy, 1)
    eq_(cts[0].ryz, 0)
    eq_(cts[0].ty, 0)
    eq_(cts[0].rzx, 0)
    eq_(cts[0].rzy, 0)
    eq_(cts[0].rzz, 1)
    eq_(cts[0].tz, 0)
    eq_(cts[1].chain_id, '[SO4]A:97')
    eq_(cts[1].rxx, 1)
    eq_(cts[1].rxy, 0)
    eq_(cts[1].rxz, 0)
    eq_(cts[1].tx, 0)
    eq_(cts[1].ryx, 0)
    eq_(cts[1].ryy, 1)
    eq_(cts[1].ryz, 0)
    eq_(cts[1].ty, 0)
    eq_(cts[1].rzx, 0)
    eq_(cts[1].rzy, 0)
    eq_(cts[1].rzz, 1)
    eq_(cts[1].tz, 0)
    eq_(cts[2].chain_id, 'B')
    eq_(cts[2].rxx, 1)
    eq_(cts[2].rxy, 0)
    eq_(cts[2].rxz, 0)
    eq_(cts[2].tx, 32.45)
    eq_(cts[2].ryx, 0)
    eq_(cts[2].ryy, -1)
    eq_(cts[2].ryz, 0)
    eq_(cts[2].ty, 39.16)
    eq_(cts[2].rzx, 0)
    eq_(cts[2].rzy, 0)
    eq_(cts[2].rzz, -1)
    eq_(cts[2].tz, 38.79)


@patch('hope.domain.features.providers.pisa.pisa')
def test_get_chain_transformations_pdb_entry_status_not_ok(mock_pisa):
    test_data = "<pisa_multimers>" + \
                "  <status>Ok</status>" + \
                "  <pdb_entry>" + \
                "    <pdb_code>2lax</pdb_code>" + \
                "    <status>No symmetry operations</status>" + \
                "  </pdb_entry>" + \
                "</pisa_multimers>"
    mock_pisa.get_assemblies_xml.return_value = test_data
    cts, ias = PisaFeatureProvider._get_chain_transformations('2lax', 1, 1)
    eq_(cts, [])
    eq_(ias, [])


@patch('hope.domain.features.providers.pisa.pisa')
def test_get_chain_transformations_total_asm_zero(mock_pisa):
    test_data = "<pisa_multimers>" + \
                "  <status>Ok</status>" + \
                "  <pdb_entry>" + \
                "    <pdb_code>1mom</pdb_code>" + \
                "    <status>Ok</status>" + \
                "    <total_asm>0</total_asm>" + \
                "  </pdb_entry>" + \
                "</pisa_multimers>"
    mock_pisa.get_assemblies_xml.return_value = test_data
    cts, ias = PisaFeatureProvider._get_chain_transformations('1mom', 1, 1)
    eq_(cts, [])
    eq_(ias, [])


@patch('hope.domain.features.providers.pisa.pisa')
def test_get_chain_transformations_pdb_code_not_found(mock_pisa):
    test_data = "<pisa_multimers>" + \
                "  <status>Ok</status>" + \
                "  <pdb_entry>" + \
                "    <pdb_code>1mom</pdb_code>" + \
                "    <status>Ok</status>" + \
                "    <total_asm>0</total_asm>" + \
                "  </pdb_entry>" + \
                "</pisa_multimers>"
    mock_pisa.get_assemblies_xml.return_value = test_data
    cts, ias = PisaFeatureProvider._get_chain_transformations('1crn', 1, 1)
    eq_(cts, [])
    eq_(ias, [])
