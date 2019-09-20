import logging

_log = logging.getLogger(__name__)


def reports_problem_structure(exception):
    """Structures that throw these exceptions must be avoided in the future"""

    msg = str(exception).replace('\n', ' ')

    # Yasara/Hommod output:
    if 'has more bonds than this chemical element can form' in msg:
        _log.debug("exception reports too many bonds")
        return True
    elif 'has incorrect atom names or backbone bonds' in msg:
        _log.debug("exception reports incorrect atom names or backbone bonds")
        return True
    elif 'Backbone atoms are missing' in msg:
        _log.debug("exception reports missing backbone")
        return True
    elif ' could not be assigned a GAFF atom type' in msg:
        _log.debug("exception reports exotic atom")
        return True
    elif 'occurs more than once after cleaning' in msg:
        _log.debug("exception reports broken chain")
        return True
    elif 'is so exotic, that nobody has derived suitable Van der Waals parameters yet' in msg:
        _log.debug("exception reports exotic atom")
        return True
    elif 'contains so many residues, that the PDB numbering scheme is exhausted' in msg:
        _log.debug("exception reports model is too big")
        return True
    elif 'The central atom of an improper dihedral must always have 3 bonds in the force fields' in  msg:
        _log.debug("exception reports improper dehedral bonding")
        return True
    elif 'No protein chains found' in msg:
        _log.debug("exception reports no protein chains or C-alpha only")
        return True
    elif 'The template sequence in the alignment does not match the template object' in msg:
        _log.debug("exception reports strange residues")
        return True
    elif 'Rebuilding the C-terminus is only possible if at least one oxygen atom is present, but currently both are missing at' in msg:
        _log.debug("exception reports missing C-terminal oxygen")
        return True
    elif 'During modeling, yasara changed the chains' in msg:
        _log.debug("exception reports changing chain order")
        return True
    elif 'yasara generated a model that doesn\'t match the input alignment' in msg:
        _log.debug("exception reports changing sequence")
        return True
    elif 'not found in the force field' in msg:
        _log.debug("exception reports missing force field parameters")
        return True
    elif 'could not be parsed successfully' in msg:
        _log.debug("exception reports syntax error")
        return True

    _log.debug("exception reports nothing")
    return False
