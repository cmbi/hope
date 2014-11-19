from hope.storage import storage


class UserSequenceProvider(object):
    def get_sequence(self, report_id):
        report = storage.find_one('reports', {'_id': report_id})
        for sequence_id in report['sequences']:
            sequence = storage.find_one('sequences', {'_id': sequence_id})
            if sequence['source'] == 'user':
                return sequence['residues']
        return None
