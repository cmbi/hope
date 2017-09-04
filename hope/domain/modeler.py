import logging

from hope.services.hommod import modeling_service


_log = logging.getLogger(__name__)


def from_sequence(target_sequence, target_position, template_id):

    if target_position < 1 or target_position > len(target_sequence):
        raise ValueError("position {} out of range 1-{}"
                         .format(target_position, len(target_sequence)))

    _log.info("Modeling from sequence")
    return modeling_service.run(target_sequence, target_position, 'HUMAN',
                                template_id)
