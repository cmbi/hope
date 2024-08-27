import logging
import math
import re
from functools import partial, reduce
from copy import copy
from typing import Dict

from hope.services.uniprot import uniprot
from hope.services.rcsb import rcsb
from hope.services.mrs import mrs_search
from hope.domain.stability_checker import is_structure_unstable
from hope.controllers.blacklist import blacklist_has_entry


__all__ = ['is_swissprot_good_enough',
           'select_best_pdb',
           'select_best_of2_pdb',
           'select_best_af_pdb',
           'select_best_swissprot',
           'select_best_uniprot',
           'select_best_swissprot_uniprot']

_log = logging.getLogger(__name__)


mrs_structure_databank = "pdbfinder"


def filter_by_id(hits, id_):
    return list(filter(lambda hit: hit['id'].lower() == id_.lower(), hits))


def select_best_of2_pdb(hits, af_hits, user_position):
    best_pdb = select_best_pdb(hits, user_position)
    # best_af_pdb will fail with the older test_tasks.py, this try statement skips the error
    try:
        best_af_pdb = select_best_af_pdb(af_hits, user_position)
    except IndexError:
        return best_pdb

    # to catch TypeError when best_pdb or best_af_pdb are returned None,
    # convert the errors in a decision tree.
    try:
        # return PDB when structure
        if best_pdb['hit_type'] == 'STRUCTURE':
            return best_pdb
    except TypeError:
        try:
            # When no PDB hit, return AF
            if best_af_pdb['hit_type'] == 'STRUCTURE' or 'TEMPLATE':
                return best_af_pdb
        except TypeError:
            # If no hits return None
            return None
    try:
        # Else if PDB is template and AF is structure, return AF
        if best_af_pdb['hit_type'] == 'STRUCTURE':
            return best_af_pdb
    except TypeError:
        # If no AF return PDB
        return best_pdb
    else:
        # If PDB is template and AF is template, return PDB if identity is at least 98% and
        # higher than AF identity. Otherwise return AF
        if best_pdb['hit_type'] == 'TEMPLATE' and best_af_pdb['hit_type'] == 'TEMPLATE':
            # Structure usually beats model, unless the model can be based on a
            # highly identical template (over 98%)
            if calc_percentage_identity(best_pdb) >= 98 > calc_percentage_identity(best_af_pdb):
                return best_pdb
            else:
                return best_af_pdb

    """
            try:
            if best_pdb['hit_type'] == 'TEMPLATE' and best_af_pdb['hit_type'] == 'TEMPLATE':
                # Structure usually beats model, unless the model can be based on a
                # highly identical template (over 98%)
                if calc_percentage_identity(best_pdb) >= 98 > calc_percentage_identity(best_af_pdb):
                    return best_pdb
                else:
                    return best_af_pdb
        except TypeError:
            return None
    """
    """
    # if the error tree is not nice, this does the same
    if best_pdb['hit_type'] == 'STRUCTURE':
        _log.info("hallo1pdb")
        return best_pdb
    elif best_pdb['hit_type'] == 'TEMPLATE' and best_af_pdb['hit_type'] == 'STRUCTURE':
        _log.info("hallo2af")
        return best_af_pdb
    elif best_pdb['hit_type'] == 'TEMPLATE' and best_af_pdb['hit_type'] == 'TEMPLATE':
        # Structure usually beats model, unless the model can be based on a
        # highly identical template (over 90%)
        if calc_percentage_identity(best_pdb) >= 98 > calc_percentage_identity(best_af_pdb):
            _log.info("hallo3pdb")
            return best_pdb
        _log.info("hallo4af")
        return best_af_pdb
    """


def select_best_af_pdb(blast_hits, query_position):
    _log.info("Selecting the best AF-PDB for position {}".format(query_position))

    # Give each hsp a separate blast hit for convenience:
    blast_hits = _split_by_hsp(blast_hits)

    # Filter hits that are outside the alignment and don't have the required
    # modeling percentage.
    filtered_hits = list(
            filter(partial(_is_position_inside_alignment, query_position), blast_hits))
    filtered_hits = list(
            filter(_has_required_modeling_percentage, filtered_hits))
    filtered_hits = list(
            filter(_has_sufficient_length, filtered_hits))
    filtered_hits = list(
            filter(_not_in_blacklist, filtered_hits))
    filtered_hits = list(
            filter(_af_model_exists, filtered_hits))

    # This function could be used in the future to check for if the mutation is in a high confidence location,
    # or something that looks like it. The function has to be built first though...
    """
    filtered_hits = list(
            filter(has_enough_confidence, filtered_hits))
    """

    if len(filtered_hits) == 0:
        return None

    # Set the hit type to either STRUCTURE or TEMPLATE
    for fh in filtered_hits:
        _set_hit_type(fh)

    if len(filtered_hits) == 1:
        best = filtered_hits[0]
    else:
        # Select best
        best = reduce(_pick_best_af_pdb_hit, filtered_hits, None)
    # Check if structure is unstable
    # best['unstable'] = is_structure_unstable(best['id'])
    best['unstable'] = False
    _log.info("Best PDB is '{}'".format(best['id'] if best else None))
    return best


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
    #filtered_hits = list(
    #        filter(has_usable_backbone, filtered_hits))
    filtered_hits = list(
            filter(_has_allowed_method, filtered_hits))
    filtered_hits = list(
            filter(_has_sufficient_length, filtered_hits))
    filtered_hits = list(
            filter(_not_in_blacklist, filtered_hits))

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
    # best['unstable'] = is_structure_unstable(best['id'])
    best['unstable'] = False
    _log.info("Best PDB is '{}'".format(best['id'] if best else None))
    return best


def select_best_swissprot(blast_hits, query_position):
    _log.info("Selecting the best swissprot")

    # Filter hits that are outside the alignment
    filtered_hits = list(
        filter(partial(_is_position_inside_alignment, query_position), blast_hits))
    filtered_hits = list(
            filter(_has_sufficient_length, filtered_hits))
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
    alignment_query_length = len(hsp['queryAlignment'].replace('-', '')) - 1
    alignment_query_end = alignment_query_start + alignment_query_length

    alignment_subject_start = hsp['subjectStart']
    alignment_subject_length = len(hsp['subjectAlignment'].replace('-', '')) - 1
    alignment_subject_end = alignment_subject_start + alignment_subject_length

    _log.debug("testing whether postion {} is inside alignment\n{} {} {}\n{} {} {}"
               .format(query_position, alignment_query_start,
                       hsp['queryAlignment'], alignment_query_end,
                       alignment_subject_start, hsp['subjectAlignment'],
                       alignment_subject_end))

    # if query_position >= alignment_query_start and query_position <= alignment_query_end:
    if alignment_query_start <= query_position <= alignment_query_end:
        # Check that there's no gap:
        n = alignment_query_start - 1
        for i in range(len(hsp['queryAlignment'])):
            if hsp['queryAlignment'][i].isalpha():
                n += 1
                if n == query_position:
                    return hsp['subjectAlignment'][i].isalpha()

    _log.debug(f"{query_position} is not in the alignment of {blast_hit['id']}")
    return False


def _has_sufficient_length(blast_hit):
    """
    Check whether blast_hit has the required length in order to have a hssp entry.

    Hssp accepts 25 AA or longer
    """

    for hsp in blast_hit['hsps']:
        nalign = 0
        for i in range(len(hsp['queryAlignment'])):
            if hsp['queryAlignment'][i].isalpha() and hsp['subjectAlignment'][i].isalpha():
                nalign += 1
        if nalign > 100:
            return True

    _log.debug(f"hit {blast_hit['id']} is not long enough")
    return False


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


def has_usable_backbone(doc):
    """
    Check whether blast_hit has actual backbone atoms, not just C-alphas.

    This is determined by checking there's a dssp entry for it.
    """

    # We can handle blast hit input as well as plain pdb_accession codes
    if isinstance(doc, dict):
        pdb_ac = doc['id']
    else:
        pdb_ac = doc

    # Get data for each hit from dssp
    try:
        dssp_entry = mrs_search.call(
            'GetEntry', 'dssp', pdb_ac)

        _log.debug('got a dssp entry for {}'.format(pdb_ac))

        if len(dssp_entry) == 0:
            return False

        # find header
        header_index = None
        lines = dssp_entry.strip().split('\n')
        for index, line in enumerate(lines):
            if line.startswith("  #  RESIDUE"):
                header_index = index
                break

        if header_index is None:
            return False

        # if there are residues, they should be under the header
        return len(lines[header_index + 1:]) > 0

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
        _log.debug("lookup pdb for {}".format(blast_hit['id']))

        pdb_entry = rcsb.get_pdb_header(blast_hit['id'])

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
                        _log.warning("Cannot convert resolution from {}: {}".format(line, str(e)))

        _log.debug("{} has method {} and resolution {}"
                   .format(blast_hit['id'], method, resolution))

        return method in ['X-RAY DIFFRACTION', 'ELECTRON MICROSCOPY'] and \
            resolution is not None and resolution <= 4.0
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
    if blast_hit['hsps'][0]['identity'] >= (alignment_query_length * 0.97):
        blast_hit['hit_type'] = 'STRUCTURE'
    else:
        blast_hit['hit_type'] = 'TEMPLATE'


def _pick_best_af_pdb_hit(pdb_hit1, pdb_hit2):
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

    # Get data for each hit from alphafold-human
    try:
        h1_alphaf_entry = mrs_search.call(
            'GetEntry', 'alphafold-human', pdb_hit1['id'])
    except Exception as e:
        if "does not exist in databank alphafold-human" in str(e):
            h1_alphaf_entry = ""
        else:
            raise

    try:
        h2_alphaf_entry = mrs_search.call(
            'GetEntry', 'alphafold-human', pdb_hit2['id'])
    except Exception as e:
        if "does not exist in databank alphafold-human" in str(e):
            h2_alphaf_entry = ""
        else:
            raise

    h1_mid_len = len(pdb_hit1['hsps'][0]['midline'])
    h2_mid_len = len(pdb_hit2['hsps'][0]['midline'])

    # Decide which hit is "best"
    if pdb_hit1['hit_type'] == 'STRUCTURE':
        if pdb_hit2['hit_type'] == 'TEMPLATE':
            # Structure beats model template
            return pdb_hit1

    elif pdb_hit1['hit_type'] == 'TEMPLATE':
        if pdb_hit2['hit_type'] == 'STRUCTURE':
            # structure beats model template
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
    if _pdbf_is_later(h1_alphaf_entry, h2_alphaf_entry):
        return pdb_hit1
    elif _pdbf_is_later(h2_alphaf_entry, h1_alphaf_entry):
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

    # Get data for each hit
    try:
        h1_pdbf_entry = mrs_search.call(
            'GetEntry', mrs_structure_databank, pdb_hit1['id'])
    except Exception as e:
        if f"does not exist in databank {mrs_structure_databank}" in str(e):
            h1_pdbf_entry = ""
        else:
            raise

    try:
        h2_pdbf_entry = mrs_search.call(
            'GetEntry', mrs_structure_databank, pdb_hit2['id'])
    except Exception as e:
        if f"does not exist in databank {mrs_structure_databank}" in str(e):
            h2_pdbf_entry = ""
        else:
            raise

    # If the second pdb hit has an experimental method of other, we know the
    # first pdb hit is better.
    if "Exp-Method   : OTHER" in h2_pdbf_entry:
        return pdb_hit1

    # Find the experimental method, length of the alignment, and resolution.
    h1_has_resolution = "Exp-Method   : X" in h1_pdbf_entry or "Exp-Method   : EM" in h1_pdbf_entry
    h2_has_resolution = "Exp-Method   : X" in h2_pdbf_entry or "Exp-Method   : EM" in h2_pdbf_entry
    h1_mid_len = len(pdb_hit1['hsps'][0]['midline'])
    h2_mid_len = len(pdb_hit2['hsps'][0]['midline'])
    if h1_has_resolution:
        m = re.search(r"\s+Resolution\s+:\s+(\d+\.?\d+)", h1_pdbf_entry)
        if m:
            h1_res = float(m.group(1))
        else:
            _log.debug("Resolution value not found for '{}'".format(
                pdb_hit1['id']))

    if h2_has_resolution:
        m = re.search(r"\s+Resolution\s+:\s+(\d+\.?\d+)", h2_pdbf_entry)
        if m:
            h2_res = float(m.group(1))
        else:
            _log.debug("Resolution value not found for '{}'".format(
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
            # residues in length), go for the X-ray/EM structure instead of the
            # NMR structure.
            if h1_has_resolution:
                if h2_has_resolution:
                    # Go for the X-ray/EM structure with highest resolution (lower
                    # value is better)
                    if h1_res == h2_res:
                        # They are the same, so pick alphabetically. This is
                        # done at the end.
                        pass
                    if h1_res > h2_res:
                        return pdb_hit2
                    if h1_res < h2_res:
                        return pdb_hit1
                else:
                    # one is X-ray/EM, two is not, return one
                    return pdb_hit1
            else:
                if h2_has_resolution:
                    # one is not an X-ray/EM structure but two is, return two
                    return pdb_hit2
                else:
                    # Both are not X-ray/EM, compare the hits on bitScore.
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
    if _pdbf_is_later(h1_pdbf_entry, h2_pdbf_entry):
        return pdb_hit1
    elif _pdbf_is_later(h2_pdbf_entry, h1_pdbf_entry):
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

    return int(date_1.replace('-', '0')) < int(date_2.replace('-', '0'))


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
    # elif aligned > 11 and aligned <= 450:
    elif 11 < aligned <= 450:
        return 480 * pow(aligned, -0.32 * (1 + pow(math.e, -aligned / 1000)))
    else:
        return 19.5


def get_uniprot_ac(db, id_):
    entry = uniprot.get_dataset_entry(db, id_)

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

def _af_model_exists(blast_hit: Dict):
    if rcsb.af_pdb_file_exists(blast_hit['id']):
        return True

    _log.debug(f"{blast_hit['id']} alphafold model does not exist")
    return False
