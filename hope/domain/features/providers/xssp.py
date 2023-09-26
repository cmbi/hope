import itertools
import logging
import re
from functools import partial

from hope.domain.factory import make_point_feature
from hope.services.xssp import xssp


_log = logging.getLogger(__name__)


class HsspFeatureProvider(object):
    RE_CHAINS = re.compile(r'#=GF CC DBREF\s+[1-9][A-Z0-9]{3}\s+([A-Z0-9])')
    RE_ID = re.compile(r'#=GF\s+ID (.*)')
    RE_SAME = re.compile(r'#=GF CC Chain (.+) is considered to be the same as (.+)')
    RE_NUM_ALIGNED = re.compile(r'#=GF\s+SQ\s+([0-9]+)')
    RE_RI = re.compile(r'#=GF\s+RI\s+(\d+)\s+(\d+)\s+([A-Z])\s+' +
                       r'([A-Z])  ([\s.\-+><\w\d]{9})\s+(\d+)\s+' +
                       r'(\d+[A-Z]?)\s+(\d+)\s+(\d+)\s+(\d+)')
    RE_PR = re.compile(r'#=GF PR\s+(\d+)\s+(\d+ [A-Z]|\s+)\s+\s+((\d+\s+){20})([\d]+).*')
    RE_AND = re.compile(r', | and ')

    @staticmethod
    def get_features(input_type, output_type, input_data, chain=None):
        assert input_data is not None

        _log.info("Getting features for '{}' from XSSP".format(input_type))

        hssp_data = xssp.create(input_type, output_type, input_data)

        features = HsspFeatureProvider._parse(hssp_data, chain)

        return features

    @staticmethod
    def _parse(hssp_data, chain):
        assert hssp_data is not None

        if hssp_data == "":
            return []

        # Loop through the file to retrieve the list of chains, this should be
        # defined in the header so this shouldn't take to much time.
        pdb_chains = [m.group(1) for m in re.finditer(
            HsspFeatureProvider.RE_CHAINS, hssp_data)]
        if len(pdb_chains) == 0:
            pdb_chains.append('DUMMY')

        _log.debug("Found chains '{}' in HSSP file".format(pdb_chains))

        lines = HsspFeatureProvider._get_lines_for_chain(hssp_data, chain)
        hssp_data = '\n'.join(lines)

        m_aligned = re.search(HsspFeatureProvider.RE_NUM_ALIGNED, hssp_data)
        num_aligned = None if not m_aligned else int(m_aligned.group(1))

        # VARIABILITY_HSSP features are in the ignore list. Just don't make them
        # here.
        # var_features = map(partial(self._make_var_feature, num_aligned),
        #                 re.finditer(self.RE_RI, hssp_data))
        # assert None not in var_features

        #pr_features = []
        #for i, match in enumerate(
                    #re.finditer(HsspFeatureProvider.RE_PR, hssp_data)):
            #pf = HsspFeatureProvider._make_profile_features(num_aligned, match)
            #pr_features.append(pr)

        pr_features = []
        skipped = 0
        for match in re.finditer(HsspFeatureProvider.RE_PR, hssp_data):
            seq_pos = int(match.group(1))
            pdb_pos = match.group(2)
            _log.debug("POS: {}, PDB_POS: {}".format(seq_pos, pdb_pos));

            # If the pdb_pos is None the line contains no profile data and
            # instead represents an insertion. mkhssp has incremented the
            # sequence number for this, but that messes up alignment of
            # features.
            if pdb_pos is None:
                skipped += 1
                continue

            _log.debug("ALIGNED: {}, SKIPPED: {}".format(num_aligned, skipped))

            pf = HsspFeatureProvider._make_profile_features(num_aligned,
                                                            match,
                                                            seq_pos - skipped)
            pr_features.extend(pf)

        assert None not in pr_features
        return pr_features

    @staticmethod
    def _get_lines_for_chain(hssp_data, chain):
        if chain is not None:
            current_chains = set([])
            lines = []
            for line in hssp_data.splitlines():
                lines.append(line)

                m = HsspFeatureProvider.RE_ID.match(line)
                if m:
                    id_ = m.group(1)
                    if '/' in id_:
                        chain_id = id_.split('/')[1]
                        current_chains.add(chain_id)

                m = HsspFeatureProvider.RE_SAME.match(line)
                if m:
                    chain_id1 = m.group(1)
                    chain_ids = HsspFeatureProvider.RE_AND.split(m.group(2))
                    current_chains.add(chain_id1)
                    for chain_id in chain_ids:
                        current_chains.add(chain_id)

                m = HsspFeatureProvider.RE_CHAINS.match(line)
                if m:
                    chain_id = m.group(1)
                    current_chains.add(chain_id)

                m = HsspFeatureProvider.RE_PR.match(line)
                if m:
                    pdbno = m.group(2).strip()
                    if len(pdbno) > 0:
                        chain_id = m.group(2).split()[1]
                        current_chains.add(chain_id)

                if line.strip() == '//':
                    if chain in current_chains:
                        return lines

                    current_chains = set([])
                    lines = []

            raise ValueError("Chain not found: {}".format(chain))
        else:  # no chain
            return hssp_data.splitlines()

    @staticmethod
    def _make_var_feature(num_aligned, match):
        hssp_position = int(match.group(1))
        nocc = float(match.group(9))
        score = float(match.group(10))

        # Determine the reliability: add one to nalign as the query sequence is
        # counted in nocc but not in nalign.
        reliability = nocc / (num_aligned + 1)

        feature = make_point_feature('VARIABILITY_HSSP', 'hssp', hssp_position)
        feature['note'] = str(reliability)
        feature['score'] = score

        return feature

    @staticmethod
    def _make_profile_features(num_aligned, match, hssp_position):
        features = []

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
            mutant = 'VLIMFWYGAPSTCHRKQEND'[pos]

            _log.debug("make PROFILE_HSSP feature with position={}, score={}, mutant={}".format(hssp_position, score, mutant))

            # Create a new feature
            feature = make_point_feature('PROFILE_HSSP', 'hssp', hssp_position)
            feature['note'] = str(reliability)
            feature['score'] = score
            feature['mutant'] = mutant
            features.append(feature)
        return features
