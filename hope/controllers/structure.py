import logging

_log = logging.getLogger(__name__)


def reports_problem_structure(exception):
    """Structures that throw these exceptions must be avoided in the future"""

    msg = str(exception).replace('\n', ' ')

    # Yasara output:
    if 'has more bonds than this chemical element can form' in msg:
        _log.debug("exception reports too many bonds")
        return True
    elif 'Backbone atoms are missing' in msg:
        _log.debug("exception reports missing backbone")
        return True
    elif ' could not be assigned a GAFF atom type' in msg:
        _log.debug("exception reports exotic atom")
        return True

    _log.debug("exception reports nothing")
    return False
