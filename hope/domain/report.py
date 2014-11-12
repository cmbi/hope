import logging

from celery import chord, group


_log = logging.getLogger(__name__)


def create_report(sequence, position, mutation):
    _log.info(("Creating report for sequence '{}' with mutation " +
              "'{}' for wildtype '{}' at position '{}'").format(
                  sequence[:20] + "...", mutation,
                  sequence[position:position+1], position + 1))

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
    from hope import tasks
    workflow = group(
        chord(
            tasks.blast_pdb.s(sequence, position),
            group(
                chord(
                    tasks.gather_structure_model_data.s(sequence, position),
                    group(
                        tasks.gather_hssp_data.s(),
                        tasks.create_stills.s(position, mutation),
                        tasks.create_movies.s(position, mutation)
                    )
                ),
                tasks.gather_pisa_data.s()
            )
        ),
        chord(
            tasks.blast_swissprot_uniprot.s(sequence, position),
            group(
                tasks.gather_esp_data.s(),
                tasks.gather_uniprot_data.s(),
                tasks.gather_das_data.s()
            )
        ),
        tasks.gather_interpro_data.s(sequence)
    )
    result = workflow.delay()

    _log.info("Celery id is '{}'".format(result.id))

    return result.id
