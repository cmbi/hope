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

        obo_term = go.run('ontologies/GO/terms?obo_id=%s' % accession_code)
        obo_term = obo_term['_embedded']['terms'][0]

        term = {}
        term['id'] = accession_code
        if "obo_synonym" in obo_term and obo_term["obo_synonym"] is not None:
            for entry in obo_term["obo_synonym"]:
                if 'name' in entry and entry['name'] is not None:
                    term['name'] = entry['name']
                    break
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
        term_parents = go.run(
                'ontologies/go/terms/http%%253A%%252F%%252Fpurl.obolibrary.org%%252Fobo%%252F%s/parents'
                % accession_code.replace(':', '_'))
        if '_embedded' not in term_parents:
            return []

        term_parents = set([term['obo_id'] for term in
                            term_parents['_embedded']['terms']
                            if term['obo_id'] is not None])
        return list(term_parents)

    def _get_all_parents(self, accession_code):
        _log.info("Getting all parents for {}".format(accession_code))

        result = set()
        nipars_checked = set()
        queue = [accession_code]
        while len(queue) > 0:
            next_accession_code = queue.pop()
            _log.debug('Processing term {}'.format(next_accession_code))

            # When there are no parents, an obo_id of null is returned.
            term_parents = go.run(
                    'ontologies/go/terms/http%%253A%%252F%%252Fpurl.obolibrary.org%%252Fobo%%252F%s/parents'
                    % next_accession_code.replace(':', '_'))
            if '_embedded' not in term_parents:
                continue
            term_parents = set([term['obo_id'] for term in
                                term_parents['_embedded']['terms']
                                if term['obo_id'] is not None])

            # Add all parents to result
            result |= term_parents

            # Add all parents to the queue to see if they have parents.
            #
            # Only add parents that haven't yet been checked. This will speed
            # things up a bit.
            nipars = term_parents - self.interesting_parents
            for nipar in nipars:
                if nipar not in nipars_checked:
                    queue.append(nipar)
                    nipars_checked.add(nipar)
        return list(result)

    def _get_interesting_parents(self, accession_code):
        _log.info("Getting interesting parents for {}".format(accession_code))

        result = set()
        nipars_checked = set()
        queue = [accession_code]
        while len(queue) > 0:
            next_accession_code = queue.pop()
            _log.debug('Processing term {}'.format(next_accession_code))

            # When there are no parents, an obo_id of null is returned.
            term_parents = go.run(
                    'ontologies/go/terms/http%%253A%%252F%%252Fpurl.obolibrary.org%%252Fobo%%252F%s/parents'
                    % next_accession_code.replace(':', '_'))
            if '_embedded' not in term_parents:
                continue
            term_parents = set([term['obo_id'] for term in
                                term_parents['_embedded']['terms']
                                if term['obo_id'] is not None])

            # Add all interesting parents in the result to the return value.
            # This is the set intersection of the interesting_parents with the
            # term_parents.
            ipars = self.interesting_parents & term_parents
            result = result | ipars

            # Add all non-interesting parents to the queue to see if they have
            # interesting parents. This is the set difference of the
            # term_parents with the interesting_parents.
            #
            # Only add parents that haven't yet been checked. This will speed
            # things up a bit.
            nipars = term_parents - self.interesting_parents
            for nipar in nipars:
                if nipar not in nipars_checked:
                    queue.append(nipar)
                    nipars_checked.add(nipar)
        return list(result)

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
