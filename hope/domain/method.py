import logging
import math
import re
from functools import partial, reduce
from copy import copy

from hope.services.uniprot import uniprot
from hope.services.rcsb import get_pdb_header
from hope.services.mrs import mrs_search
from hope.domain.stability_checker import is_structure_unstable
from hope.controllers.blacklist import blacklist_has_entry



__all__ = ['is_swissprot_good_enough',
           'select_best_pdb',
           'select_best_swissprot',
           'select_best_uniprot',
           'select_best_swissprot_uniprot']

_log = logging.getLogger(__name__)


def select_best_pdb(blast_hits, query_position):
    _log.info("Selecting the best PDB for position {}".format(query_position))

    # Give each hsp a separate blast hit for convenience:
    blast_hits = _split_by_hsp(blast_hits)

    # Filter hits that are outside the alignment and don't have the required
    # modeling percentage.
    filtered_hits = list(
            filter(partial(_is_position_inside_alignment, query_position), blast_hits))
    filtered_hits = list(
            filter(_has_required_modeling_percentage, filtered_hits))
    filtered_hits = list(
            filter(_has_usable_backbone, filtered_hits))
    filtered_hits = list(
            filter(_has_allowed_method, filtered_hits))
    filtered_hits = list(
            filter(_has_sufficient_length, filtered_hits))

    # Use a blacklisted structure if it's the only structure available:
    remaining_hits = list(
            filter(_not_in_blacklist, filtered_hits))
    if len(remaining_hits) > 0:
        filtered_hits = remaining_hits
    else:
        _log.debug("using blacklisted structures, because there's no other option")

    if len(filtered_hits) == 0:
        return None

    # Set the hit type to either STRUCTURE or TEMPLATE
    for fh in filtered_hits:
        _set_hit_type(fh)

    if len(filtered_hits) == 1:
        best = filtered_hits[0]
    else:
        # Select best
        best = reduce(_pick_best_pdb_hit, filtered_hits, None)
    # Check if structure is unstable
    #best['unstable'] = is_structure_unstable(best['id'])
    best['unstable'] = False
    _log.info("Best PDB is '{}'".format(best['id'] if best else None))
    return best


def select_best_swissprot(blast_hits, query_position):
    _log.info("Selecting the best swissprot")

    # Filter hits that are outside the alignment
    filtered_hits = list(
        filter(partial(_is_position_inside_alignment, query_position), blast_hits))
    filtered_hits = list(
        filter(_is_existing_uniprot_entry, filtered_hits))
    if len(filtered_hits) == 0:
        return None

    # Select best
    best = reduce(_pick_best_sprot_uniprot_hit, filtered_hits, None)
    _log.info("Best sprot is '{}'".format(best['id'] if best else None))
    return best


def select_best_uniprot(blast_hits, query_position):
    _log.info("Selecting the best uniprot")

    # Filter hits that are outside the alignment
    filtered_hits = list(
        filter(partial(_is_position_inside_alignment, query_position), blast_hits))
    filtered_hits = list(
        filter(_is_existing_uniprot_entry, filtered_hits))
    if len(filtered_hits) == 0:
        return None

    # Select best
    best = reduce(_pick_best_sprot_uniprot_hit, filtered_hits, None)
    _log.info("Best uniprot is '{}'".format(best['id'] if best else None))
    return best


def select_best_swissprot_uniprot(sprot_hit, uniprot_hit):
    _log.info(("Selecting the best between sprot hit '{}' and uniprot " +
              "hit '{}'").format(sprot_hit, uniprot_hit))

    # Select best
    best = reduce(_pick_best_sprot_uniprot_hit, [sprot_hit, uniprot_hit], None)
    _log.info("Best sprot/uniprot is '{}'".format(best['id'] if best else None))
    return best


def is_swissprot_good_enough(swissprot_hit):
    if swissprot_hit and calc_percentage_identity(swissprot_hit) > 95:
        return True
    return False


def _is_position_inside_alignment(query_position, blast_hit):
    """
    Checks whether the position is inside of the alignment for the given blast
    hit.

    :param query_position: The position to check.
    :param blast_hit: The blast hit alignment to check against.
    :return: True if the position is outside of the alignment, False otherwise.
    """

    hsp = blast_hit['hsps'][0]

    alignment_query_start = hsp['queryStart']
    alignment_query_length = len(hsp['queryAlignment'].replace('-','')) - 1
    alignment_query_end = alignment_query_start + alignment_query_length

    alignment_subject_start = hsp['subjectStart']
    alignment_subject_length = len(hsp['subjectAlignment'].replace('-','')) - 1
    alignment_subject_end = alignment_subject_start + alignment_subject_length

    _log.debug("testing whether postion {} is inside alignment\n{} {} {}\n{} {} {}"
               .format(query_position, alignment_query_start,
                       hsp['queryAlignment'], alignment_query_end,
                       alignment_subject_start, hsp['subjectAlignment'],
                       alignment_subject_end))

    if query_position >= alignment_query_start and query_position <= alignment_query_end:

        # Check that there's no gap:
        n = alignment_query_start - 1
        for i in range(len(hsp['queryAlignment'])):
            if hsp['queryAlignment'][i].isalpha():
                n += 1
                if n == query_position:
                    return hsp['subjectAlignment'][i].isalpha()

    return False


def _has_sufficient_length(blast_hit):
    """
    Check whether blast_hit has the required length in order to have a hssp entry.

    Hssp accepts 25 AA or longer
    """

    # Get data for each hit from pdb
    try:
        pdbf_entry = mrs_search.call(
            'GetEntry', 'PDBFINDER', blast_hit['id'])

        sequence = ''
        for line in pdbf_entry.split('\n'):
            if ':' in line:
                i = line.find(':')
                key = line[:i].strip()
                value = line[i + 1:].strip()

                if key == 'Sequence':
                    sequence = value
                    break

        return len(sequence) >= 25

    except Exception as e:
        if "does not exist in databank PDBFINDER" in str(e):
            return False
        else:
            raise


def _has_required_modeling_percentage(blast_hit):
    """
    Check whether blast_hit has the required identity in order to serve as a
    template for homology modeling.

    Apply an error margin of 5%. Hits that lie in the error margin can be used
    to create a model but are considered to have low identity.
    """
    pct_identity = calc_percentage_identity(blast_hit)
    required_modeling_pct = calc_required_modeling_percentage(blast_hit)
    if pct_identity >= (required_modeling_pct - 5):
        _log.debug("{} has the required modeling percentage".format(blast_hit['id']))
        return True
    else:
        _log.debug("{} does not have the required modeling percentage".format(blast_hit['id']))
        return False


def _has_usable_backbone(blast_hit):
    """
    Check whether blast_hit has actual backbone atoms, not just C-alphas.

    This is determined by checking there's a dssp entry for it.
    """

    # Get data for each hit from dssp
    try:
        dssp_entry = mrs_search.call(
            'GetEntry', 'dssp', blast_hit['id'])

        _log.debug('got a dssp entry for {}'.format(blast_hit['id']))

        return len(dssp_entry) > 0
    except Exception as e:
        if "does not exist in databank dssp" in str(e):
            return False
        elif "Premature end of data in tag entry" in str(e):
            return True
        else:
            raise


def _has_allowed_method(blast_hit):
    """
    Some pdb entries should be rejected because of the way they were resolved.

    This information can be found in the header of the pdb file.
    """

    # Get data for each hit from pdb
    try:
        _log.debug("lookup pdbfinder for {}".format(blast_hit['id']))

        pdb_entry = get_pdb_header(blast_hit['id'])

        method = ''
        resolution = None
        for line in pdb_entry.split('\n'):
            if line.startswith('EXPDTA '):
                method = line[7:].strip()

            elif line.startswith('REMARK ') and ' RESOLUTION. ' in line:
                if not line.strip().endswith('NOT APPLICABLE.'):
                    try:
                        rs = line.split()[3]
                        resolution = float(rs)
                    except Exception as e:
                        _log.warn("Cannot convert resolution from {}: {}".format(line, str(e)))

        _log.debug("{} has method {} and resolution {}"
                   .format(blast_hit['id'], method, resolution))

        return method in ['X-RAY DIFFRACTION', 'ELECTRON MICROSCOPY'] and \
               resolution is not None and resolution < 4.0
    except Exception as e:
        if "Not Found for url" in str(e):
            return False
        else:
            raise


def _set_hit_type(blast_hit):
    """
    Set the hit type of the given blast hit.

    If the blast_hit identity is 100%, the type is set to STRUCTURE; otherwise
    it is set to TEMPLATE.

    This also allows Trailing & Leading Deletion/Insertion/Mutation to pass as
    100% identical.

    :param blast_hit: The blast hit to set the hit type for.
    """
    alignment_query_length = len(blast_hit['hsps'][0]['queryAlignment'])
    if alignment_query_length == blast_hit['hsps'][0]['identity']:
        blast_hit['hit_type'] = 'STRUCTURE'
    else:
        blast_hit['hit_type'] = 'TEMPLATE'


def _pick_best_pdb_hit(pdb_hit1, pdb_hit2):
    _log.debug("Picking best pdb_hit between '{}' and '{}'".format(
        pdb_hit1['id'] if pdb_hit1 else None,
        pdb_hit2['id'] if pdb_hit2 else None))

    if pdb_hit1 is None:
        return pdb_hit2
    elif pdb_hit2 is None:
        return pdb_hit1

    if 'hit_type' not in pdb_hit1 or \
       'hit_type' not in pdb_hit2:
        raise ValueError("Both pdb hits must have a 'hit_type' value")

    # Get data for each hit from pdbfinder2
    try:
        h1_pdbf_entry = mrs_search.call(
            'GetEntry', 'pdbfinder2', pdb_hit1['id'])
    except Exception as e:
        if "does not exist in databank pdbfinder2" in str(e):
            h1_pdbf_entry = ""
        else:
            raise

    try:
        h2_pdbf_entry = mrs_search.call(
            'GetEntry', 'pdbfinder2', pdb_hit2['id'])
    except Exception as e:
        if "does not exist in databank pdbfinder2" in str(e):
            h2_pdbf_entry = ""
        else:
            raise

    # If the second pdb hit has an experimental method of other, we know the
    # first pdb hit is better.
    if "Exp-Method   : OTHER" in h2_pdbf_entry:
        return pdb_hit1

    # Find the experimental method, length of the alignment, and resolution.
    h1_is_xray = "Exp-Method   : X" in h1_pdbf_entry
    h2_is_xray = "Exp-Method   : X" in h2_pdbf_entry
    h1_mid_len = len(pdb_hit1['hsps'][0]['midline'])
    h2_mid_len = len(pdb_hit2['hsps'][0]['midline'])
    if h1_is_xray:
        m = re.search(r"\s+Resolution\s+:\s+(\d+\.?\d+)", h1_pdbf_entry)
        if m:
            h1_xray_res = float(m.group(1))
        else:
            _log.debug("X-Ray resolution value not found for '{}'".format(
                pdb_hit1['id']))

    if h2_is_xray:
        m = re.search(r"\s+Resolution\s+:\s+(\d+\.?\d+)", h2_pdbf_entry)
        if m:
            h2_xray_res = float(m.group(1))
        else:
            _log.debug("X-Ray resolution value not found for '{}'".format(
                pdb_hit2['id']))

    # Decide which hit is "best"
    if pdb_hit1['hit_type'] == 'STRUCTURE':
        if pdb_hit2['hit_type'] == 'TEMPLATE':
            # Structure usually beats model, unless the model can be based on a
            # highly identical template (over 90%) and the template is
            # significantly longer
            if calc_percentage_identity(pdb_hit2) > 90 and \
               h2_mid_len - h1_mid_len > 40:
                return pdb_hit2
            return pdb_hit1
        else:
            # Compare structures on length. In case both BLAST hits differ more
            # than 40 residues, take the most complete hit.
            if h1_mid_len - h2_mid_len > 40:
                return pdb_hit1
            if h2_mid_len - h1_mid_len > 40:
                return pdb_hit2

            # In case both hits have equal length (or differ less than 40
            # residues in length), go for the Xray structure instead of the
            # NMR structure.
            if h1_is_xray:
                if h2_is_xray:
                    # Go for the Xray structure with highest resolution (lower
                    # value is better)
                    if h1_xray_res == h2_xray_res:
                        # They are the same, so pick alphabetically. This is
                        # done at the end.
                        pass
                    if h1_xray_res > h2_xray_res:
                        return pdb_hit2
                    if h1_xray_res < h2_xray_res:
                        return pdb_hit1
                else:
                    # one is Xray, two is not, return one
                    return pdb_hit1
            else:
                if h2_is_xray:
                    # one is not an Xray structure but two is, return two
                    return pdb_hit2
                else:
                    # Both are NMR, compare the hits on bitScore.
                    pdb_hit1_bs = pdb_hit1['hsps'][0]['bitScore']
                    pdb_hit2_bs = pdb_hit2['hsps'][0]['bitScore']
                    if pdb_hit1_bs == pdb_hit2_bs:
                        # They are the same, so pick alphabetically. This is
                        # done at the end.
                        pass
                    if pdb_hit1_bs > pdb_hit2_bs:
                        return pdb_hit1
                    if pdb_hit1_bs < pdb_hit2_bs:
                        return pdb_hit2
    elif pdb_hit1['hit_type'] == 'TEMPLATE':
        if pdb_hit2['hit_type'] == 'STRUCTURE':
            # structure usually beats model, unless the model can be based on a
            # highly identical template (over 90%) and the template is
            # significantly longer.
            if calc_percentage_identity(pdb_hit1) > 90 and \
               h1_mid_len - h2_mid_len > 40:
                return pdb_hit1
            return pdb_hit2
        else:
            # Compare models on percentage identity.
            pdb_hit1_ident = calc_percentage_identity(pdb_hit1)
            pdb_hit2_ident = calc_percentage_identity(pdb_hit2)
            if pdb_hit1_ident - pdb_hit2_ident > 5:
                return pdb_hit1
            if pdb_hit2_ident - pdb_hit1_ident > 5:
                return pdb_hit2

            # Sequence identity almost equal (differ less than 5%) for both
            # blastHits, check the lengths.
            if h1_mid_len == h2_mid_len:
                # They are the same, so pick alphabetically. This is done at the
                # end.
                pass
            if h1_mid_len > h2_mid_len:
                return pdb_hit1
            if h1_mid_len < h2_mid_len:
                return pdb_hit2

    # If no other differences, base the decision on the date:
    if _pdbf_is_later (h1_pdbf_entry, h2_pdbf_entry):
        return pdb_hit1
    elif _pdbf_is_later (h2_pdbf_entry, h1_pdbf_entry):
        return pdb_hit2

    # The hits are equal on all properties, so pick whichever is first
    # alphabetically to circumvent problems that occur when exact matching files
    # or chains are compared (for example: 1u19)
    if pdb_hit1['id'] > pdb_hit2['id']:
        return pdb_hit2
    else:
        if pdb_hit1['sequenceId'] > pdb_hit2['sequenceId']:
            return pdb_hit2
        else:
            # The hits are identical in every way. Just pick the first.
            return pdb_hit1


def _pdbf_is_later(h1_pdbf_entry, h2_pdbf_entry):
    date_1 = None
    for line in h1_pdbf_entry.split('\n'):
        if line.startswith(" Date        : "):
            date_1 = line.split(':')[1]
            break

    date_2 = None
    for line in h2_pdbf_entry.split('\n'):
        if line.startswith(" Date        : "):
            date_2 = line.split(':')[1]
            break

    if not date_2 and date_1:
        return True
    elif not date_1:
        return False

    return int (date_1.replace ('-', '0')) < int (date_2.replace ('-', '0'))


def _pick_best_sprot_uniprot_hit(hit1, hit2):
    _log.debug("Picking best sprot/uniprot hit between '{}' and '{}'".format(
        hit1['id'] if hit1 else None,
        hit2['id'] if hit2 else None))

    if hit1 is None:
        return hit2
    elif hit2 is None:
        return hit1

    hit1_bs = hit1['hsps'][0]['bitScore']
    hit2_bs = hit2['hsps'][0]['bitScore']
    if hit1_bs == hit2_bs:
        return hit1
    if hit1_bs > hit2_bs:
        return hit1
    if hit1_bs < hit2_bs:
        return hit2


def calc_percentage_identity(blast_hit):
    """
    returns identity * 100 / query length
    """
    if not blast_hit:
        return 0

    if 'hsps' not in blast_hit:
        return 0

    identity = blast_hit['hsps'][0]['identity']
    qlength = len(blast_hit['hsps'][0]['queryAlignment']) - 1
    return identity * 100 / qlength


def calc_required_modeling_percentage(hit):
    """
    @see Twilight zone of protein sequence alignments, Burkhard Rost
    @see http:# dx.doi.org/10.1093/protein/12.2.85
    @return percentage required for modeling
    """

    if not hit:
        return 0

    if 'hsps' not in hit:
        return 0

    aligned = len(hit['hsps'][0]['midline'])
    if aligned <= 11:
        return 100.0
    elif aligned > 11 and aligned <= 450:
        return 480 * pow(aligned, -0.32 * (1 + pow(math.e, -aligned / 1000)))
    else:
        return 19.5


def mrs_uniprot_id_to_ac(db, id_):
    entry = mrs_search.call(
            'GetEntry', db, id_)

    # Technically, there can be more than one uniprot ac, but one will do.
    for line in entry.split('\n'):
        if line.startswith('AC'):
            return line.split()[1].split(';')[0]


def _split_by_hsp(blast_hits):
    """
    Makes a separate blast hit for each hsp
    """

    result_list = []
    for blast_hit in blast_hits:
        for hsp in blast_hit['hsps']:
            new_hit = copy(blast_hit)
            new_hit['hsps'] = [hsp]
            result_list.append(new_hit)

    return result_list


def _not_in_blacklist(blast_hit):
    if blacklist_has_entry(blast_hit['id']):
        _log.debug('{} is blacklisted, filtering out'.format(blast_hit['id']))
        return False

    return True


def _is_existing_uniprot_entry(blast_hit):
    return not uniprot.is_obsolete(blast_hit['id'])
