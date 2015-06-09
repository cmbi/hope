from hope.storage import storage


class UserSequenceProvider(object):
    @staticmethod
    def get_sequence(report_id):
        sequence = storage.find_one('sequences', {'report_id': report_id,
                                                  'source': 'user'})
        return sequence['residues']
