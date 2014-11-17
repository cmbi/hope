import logging

from bson.objectid import ObjectId
from celery import chord, group

from hope.domain.models import Report, Sequence
from hope.storage import storage


_log = logging.getLogger(__name__)


def create_report(sequence, position, mutation):
    _log.info(("Creating report for sequence '{}' with mutation " +
              "'{}' for wildtype '{}' at position '{}'").format(
                  sequence[:20] + "...", mutation,
                  sequence[position:position+1], position + 1))

    # Add the user sequence to the database and create a new report instance.
    # TODO: It would also be nice to use the Gateway here, but there's not
    #       provider for 'user'.
    user_sequence = Sequence(None, sequence, 'user', list())
    user_sequence_id = storage.insert('sequences', user_sequence._asdict())
    report = Report(None, position, mutation, [user_sequence_id])
    report_id = storage.insert('reports', report._asdict())

    _log.info("Report id is '{}'".format(report_id))

    # Create the workflow to run tasks asyncronously.
    #
    # TODO: celery canvas is broken. The status of the workflow is always
    #       PENDING even though the tasks are finished. This means it's
    #       impossible to know when to update the page/redirect to the result.
    #       Use this implementation so the tasks can be implemented. Hopefully
    #       when that's done, celery has been fixed.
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
                    tasks.gather_structure_model_data.s(report_id, sequence,
                                                        position),
                    group(
                        tasks.gather_hssp_data.s(report_id),
                        tasks.create_stills.s(report_id, position, mutation),
                        tasks.create_movies.s(report_id, position, mutation)
                    )
                ),
                tasks.gather_pisa_data.s(report_id)
            )
        ),
        chord(
            tasks.blast_swissprot_uniprot.s(report_id, sequence, position),
            group(
                tasks.gather_esp_data.s(report_id),
                tasks.gather_uniprot_data.s(report_id),
                tasks.gather_das_data.s(report_id)
            )
        ),
        tasks.gather_interpro_data.s(report_id, sequence)
    )
    result = workflow.delay()

    _log.info("Celery id is '{}'".format(result.id))

    storage.update('reports', {'_id': ObjectId(report_id)},
                   {'$set': {'celery_id': result.id}})

    return report_id
