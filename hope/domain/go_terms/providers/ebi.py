import logging
import os

from hope.services.ebi import go


_log = logging.getLogger(__name__)


class GoTermProvider(object):
    def __init__(self):
        self.interesting_parents = self._load_interesting_parents()
        assert isinstance(self.interesting_parents, set)

    def get_filtered_go_term(self, accession_code):
        _log.info("Getting filtered GO term for {}".format(accession_code))

        root = go.run('ontologies/go/terms?obo_id=%s' % accession_code)

        ols_terms = [term for term in root['_embedded']['terms'] if term['obo_id'] == accession_code]
        ols_term = ols_terms[0]

        term = {}
        term['id'] = accession_code
        term['name'] = ols_term['label']
        term['interesting_parents'] = []

        # Recursively set the term's parent
        interesting_parents = self._get_interesting_parents(accession_code)
        for interesting_parent in interesting_parents:
            parent_term = self.get_filtered_go_term(interesting_parent)
            if parent_term is not None:
                term['interesting_parents'].append(parent_term)

        # Only keep the term if it itself is on our shortlist, or it has a
        # parent on the shortlist) (we only want the parts of GO that we think
        # are interesting)
        if len(term['interesting_parents']) > 0 or \
           term['id'] in self.interesting_parents:
            return term
        else:
            return None

    def _get_direct_parents(self, accession_code):
        _log.info("Getting direct parents for {}".format(accession_code))

        # When there are no parents, an obo_id of null is returned.
        root = go.run('ontologies/go/parents?obo_id=%s&size=1000' % accession_code)
        if '_embedded' not in root:
            return []

        term_parents = [term['obo_id'] for term in
                        root['_embedded']['terms']
                        if term['obo_id'] is not None]

        return term_parents

    def _get_all_parents(self, accession_code):
        _log.info("Getting all parents for {}".format(accession_code))

        root = go.run('ontologies/go/ancestors?obo_id=%s&size=1000' % accession_code)
        if '_embedded' not in root:
            return []

        term_parents = [term['obo_id'] for term in
                        root['_embedded']['terms']
                        if term['obo_id'] is not None]

        return term_parents

    def _get_interesting_parents(self, accession_code):
        term_parents = set(self._get_all_parents(accession_code))

        return list(term_parents & self.interesting_parents)

    def _load_interesting_parents(self):
        with open(os.path.join(os.path.dirname(__file__),
                               'interestingGoParents.txt')) as f:
            data = f.read()

        terms = set()
        for line in data.splitlines():
            line = line.strip()

            # Skip comments and empty lines
            if line == '' or line[0] == '#':
                continue

            go_data = line.split(' >> ', 1)
            terms.add(go_data[0])
        return terms
