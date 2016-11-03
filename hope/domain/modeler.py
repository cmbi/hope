import logging

from hope.services.hommod import modeling_service


_log = logging.getLogger(__name__)


def from_sequence(target_sequence, position, template_id):
    _log.info("Modeling from sequence")
    return modeling_service.run(target_sequence, position, 'HUMAN',
                                template_id)
