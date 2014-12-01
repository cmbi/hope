from hope.storage import storage


class UserSequenceProvider(object):
    def get_sequence(self, report_id):
        sequence = storage.find_one('sequences', {'report_id': report_id,
                                                  'source': 'user'})
        return sequence['residues']
