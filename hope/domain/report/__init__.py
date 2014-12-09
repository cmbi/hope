import logging

from celery import chord, group

from hope.domain.factory import make_report, make_sequence
from hope.storage import storage


_log = logging.getLogger(__name__)


def create_report(sequence, position, mutation):
    _log.info(("Creating report for sequence '{}' with mutation " +
              "'{}' for wildtype '{}' at position '{}'").format(
                  sequence[:20] + "...", mutation,
                  sequence[position-1:position], position))

    # Add the user sequence to the database and create a new report instance.
    report_id = storage.insert('reports', make_report(sequence, position,
                                                      mutation))
    user_sequence = make_sequence(None, sequence, 'user')
    user_sequence['report_id'] = report_id
    storage.insert('sequences', user_sequence)

    _log.info("Report id is '{}'".format(report_id))

    # Create the workflow to run tasks asyncronously.
    #
    # XXX: celery canvas is broken. The status of the workflow is always
    #      PENDING even though the tasks are finished. This means it's
    #      impossible to know when to update the page/redirect to the result.
    #      Use this implementation so the tasks can be implemented. Hopefully
    #      when that's done, celery has been fixed.
    #
    # SEE: https://github.com/celery/celery/issues/2299
    #      https://github.com/celery/celery/issues/2246
    #      https://github.com/celery/celery/issues/2368
    from hope import tasks
    workflow = group(
        chord(
            tasks.blast_pdb.s(report_id, sequence, position),
            group(
                chord(
                    tasks.get_structure_features.s(report_id, sequence,
                                                   position),
                    group(
                        tasks.get_hssp_features.s(report_id),
                        tasks.create_stills.s(report_id, position, mutation),
                        tasks.create_movies.s(report_id, position, mutation)
                    )
                ),
                tasks.get_pisa_features.s(report_id)
            )
        ),
        chord(
            tasks.blast_swissprot_uniprot.s(report_id, sequence, position),
            group(
                tasks.get_esp_features.s(report_id),
                tasks.get_uniprot_features.s(report_id),
                tasks.get_reprof_features.s(report_id)
            )
        ),
        tasks.get_interpro_features.s(report_id, sequence)
    )
    result = workflow.delay()

    _log.info("Workflow celery id is '{}'".format(result.id))

    return report_id
