from __future__ import division

import itertools
import logging
import re
from functools import partial

from hope.domain.features.factory import make_feature
from hope.services.xssp import xssp


_log = logging.getLogger(__name__)


class HsspFeatureProvider(object):
    RE_CHAINS = re.compile(r'#=GF CC DBREF\s+[1-9][A-Z0-9]{3}\s+([A-Z0-9])')
    RE_ID = re.compile(r'#=GF\s+ID.*')
    RE_NUM_ALIGNED = re.compile(r'#=GF\s+SQ\s+([0-9]+)')
    RE_RI = re.compile(r'#=GF\s+RI\s+(\d+)\s+(\d+)\s+([A-Z])\s+' +
                       r'([A-Z])  ([\s.\-+><\w\d]{9})\s+(\d+)\s+' +
                       r'(\d+[A-Z]?)\s+(\d+)\s+(\d+)\s+(\d+)')
    RE_PR = re.compile(r'#=GF\s+PR\s+(\d+)\s+(\d+)\s+[A-Z]\s+((\d+\s+){20})' +
                       r'([\d]+).*')

    def get_features(self, sequence):
        assert sequence is not None
        _log.info("Getting features for '{}...' from XSSP".format(
            sequence[0:9]))

        # TODO: The java code first check hg-hssp (human genome hssp) files.
        #       Should xssp-rest also provide this?

        hssp_data = xssp.create('sequence', 'hssp_stockholm', sequence)
        features = self._parse(hssp_data)

        return features

    # TODO: Why does the java code iterate over chains when stockholm files
    #       appear to only contain one chain?
    def _parse(self, hssp_data):
        assert hssp_data is not None and hssp_data != ''

        # Loop through the file to retrieve the list of chains, this should be
        # defined in the header so this shouldn't take to much time.
        pdb_chains = [m.group(1) for m in re.finditer(self.RE_CHAINS,
                                                      hssp_data)]
        if len(pdb_chains) == 0:
            pdb_chains.append('DUMMY')

        _log.debug("Found chains '{}' in HSSP file".format(pdb_chains))

        m_aligned = re.search(self.RE_NUM_ALIGNED, hssp_data)
        num_aligned = None if not m_aligned else int(m_aligned.group(1))

        # TODO: VARIABILITY_HSSP features are in the ignore list. Why bother
        #       making them? Commented out because it result in None.
        # var_features = map(partial(self._make_var_feature, num_aligned),
        #                    re.finditer(self.RE_RI, hssp_data))
        # assert None not in var_features

        pr_features = list(itertools.chain.from_iterable(
            map(partial(self._make_profile_features, num_aligned),
                re.finditer(self.RE_PR, hssp_data))))

        assert None not in pr_features
        return pr_features

    def _make_var_feature(self, num_aligned, match):
        position = int(match.group(1))
        nocc = float(match.group(9))
        score = float(match.group(10))

        # Determine the reliability: add one to nalign as the query sequence is
        # counted in nocc but not in nalign.
        reliability = nocc / (num_aligned + 1)

        feature = make_feature('VARIABILITY_HSSP', position, position, 'hssp',
                               note=str(reliability), properties={
                                   'score': score})
        return feature

    def _make_profile_features(self, num_aligned, match):
        features = []

        # Use the position in the profile as residue number
        # This is not the number on the line as hope concatenates the chains
        # and the length of any previous chains should therefore be added to
        # the current position
        # TODO: there is only one chain in a stockholm file. Is this required?
        seq_pos = int(match.group(1))

        # Retrieve the number of sequences used for the position
        nocc = float(match.group(5))

        # Determine the reliability, add one to nalign as the query sequence
        # is counted in nocc but not in nalign
        reliability = nocc / (num_aligned + 1)

        # Loop through the amino acids
        aa_line = re.split(r'\s+', match.group(3))[:-1]
        assert len(aa_line) == 20

        for pos in range(0, 20):
            # Retrieve the profile hssp score from the line
            score = float(aa_line[pos])

            # Skip amino acids with 0 occurence
            if score <= 0.0:
                continue

            # Amino acids in the order they appear in the file
            # TODO: Parse the amino acids in case they don't always appear in
            #       this order.
            mutant = 'VLIMFWYGAPSTCHRKQEND'[pos]

            # Create a new feature
            feature = make_feature('PROFILE_HSSP', seq_pos, seq_pos, 'hssp',
                                   note=str(reliability), properties={
                                       'mutant': mutant,
                                       'score': score})

            features.append(feature)
        return features
