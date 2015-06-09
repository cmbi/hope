from nose.tools import eq_

from hope.factory import create_app


class TestReportViews(object):
    def setup(self):
        self.app = create_app({'TESTING': True}).test_client()

    def test_report_not_found(self):
        rv = self.app.get('/report/11d41a0bb6d01b783b4a1020')
        eq_(rv.status_code, 404)

    def test_get_sequence(self):
        rv = self.app.get('/get_sequence?pdb_id=3ITQ')
        eq_(rv.status_code, 200)
        eq_(rv.data.strip(),
            'KEQTIFDHKGNVIKTEDREIQIISKFEEPLIVVLGNVLSDEECDELIELSKSKLADVNDI' +
            'RTSSGAFLDDNELTAKIEKRISSINVPASHGEGLHILNYEVDQQYKAHYDYFAEHSRSAA' +
            'NNRISTLVYLNDVEEGGETFFPKLNLSVHPRKGAVYFEYFYQDQSLNELTLHGGAPVTKG' +
            'EKWIATQWVRRGTYKEQTIFDHKGNVIKTEDREIQIISKFEEPLIVVLGNVLSDEECDEL' +
            'IELSKSKLAVNDIRTSSGAFLDDNELTAKIEKRISSINVPASHGEGLHILNYEVDQQYKA' +
            'HYDYFAEHSRSAANNRISTLVYLNDVEEGGETFFPKLNLSVHPRKGAVYFEYFYQDQSLN' +
            'ELTLHGGAPVTKGEKWIATQWVRRGTYK')
