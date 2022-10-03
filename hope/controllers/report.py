import datetime
import logging
import re

from celery import chord, group

from hope.domain.factory import make_report, make_sequence
from hope.storage import storage
from hope.domain.fasta import parse_sequence
from hope.models.structure import ModelingMethod

_log = logging.getLogger(__name__)


def create_report(user_sequence, user_position, mutant, pdb_ac, uniprot_ac, modeling_method, ip_address):
    # Validate mutant
    if not mutant or len(mutant) != 1 or mutant in ['B', 'J', 'Z']:
        raise ValueError("Invalid mutant: \'{}\'".format(mutant))

    mutant = mutant.strip()

    # Validate position
    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("position {} out of range 1-{}"
                         .format(user_position, len(user_sequence)))

    if user_sequence.startswith('>'):
        user_sequence = parse_sequence(user_sequence)

    # Remove whitespace from the sequence
    user_sequence = re.sub(r'\s', '', user_sequence)

    # Make sure it's uppercase
    user_sequence = user_sequence.upper()

    if user_sequence[user_position - 1] == mutant:
        raise ValueError("Wildtype and mutant must differ")

    # If an existing report exists that isn't older than 30 days, redirect
    # to its progress page; otherwise, start a new job.
    report_query = {
        'sequence': user_sequence,
        'position': user_position,
        'mutant': mutant,
        'modeling_method': modeling_method,
        'created_on': {
            '$gt': datetime.datetime.utcnow() - datetime.timedelta(days=30)
        }
    }
    if uniprot_ac is not None:
        report_query['best_blast_su'] = {'id': uniprot_ac}

    if pdb_ac is not None:
        report_query['structure'] = {'ac_code': pdb_ac}

    report = storage.find_one('reports', report_query)
    if report is not None:
        _log.info("Found existing report: {}".format(report['_id']))

        task_status = get_status(report)
        if any([s['status'] == "FAILURE" for s in task_status]):
            _log.info("Existing report failed. Recreating.")
            recreate_report(report)
        report_id = report['_id']
    else:
        report_id = _create_report(user_sequence, user_position, mutant, pdb_ac, uniprot_ac, modeling_method, ip_address)
    return report_id


def get_user_submitted_uniprot_ac(report_id):
    report = storage.find_one('reports', {'_id': report_id})
    if report is not None and 'best_blast_su' in report and \
            report['best_blast_su'] is not None and \
            'user_submitted' in report['best_blast_su'] and \
            report['best_blast_su']['user_submitted']:

        return report['best_blast_su']['id']

    return None


def get_user_submitted_structure(report_id):
    report = storage.find_one('reports', {'_id': report_id})
    if report is not None and 'structure' in report and \
            report['structure'] is not None and \
            'user_submitted' in report['structure'] and \
            report['structure']['user_submitted']:

        return report['structure']

    return None


def forget_structure_unless_user_submitted(report_id):
    report = storage.find_one('reports', {'_id': report_id})
    if report is not None and 'structure' in report and \
            report['structure'] is not None and \
            ('user_submitted' not in report['structure'] or
             not report['structure']['user_submitted']):

        storage.update('reports', {'_id': report_id},
                       {'$set': {'structure': None}})


def get_status(report):
    _log.debug("Getting status for report {}".format(report['_id']))
    tasks = report['tasks']

    from hope.application import celery
    statuses = []

    for task in tasks:
        t_status = {'name': task['name']}

        if task['id'] is None:
            t_status['status'] = "PENDING"
        else:
            async_result = celery.AsyncResult(task['id'])
            t_status['status'] = async_result.status
            if t_status['status'] == 'FAILURE':
                t_status['error'] = str(async_result.info)
                t_status['traceback'] = str(async_result.traceback)

        statuses.append(t_status)
    return statuses


def get_modeling_method(report):
    if "modeling_method" not in report:
        return ModelingMethod.ORIGINAL

    for value in ModelingMethod:
        if value.name.upper() == report["modeling_method"].upper():
            return value

    raise ValueError("Unknown modeling method: " + report["modeling_method"])


def get_overal_status(statuses):
    status_values = [ts['status'] for ts in statuses]

    # The order of the if statements below is important
    if all([s == "SUCCESS" for s in status_values]):
        return "SUCCESS"
    else:
        if any([s == "FAILURE" for s in status_values]):
            return "FAILURE"
        elif any([s == "REVOKED" for s in status_values]):
            # XXX: Sometimes a job fails an the status of the enclosed
            #      tasks are either PENDING or REVOKED; no tasks is set to
            #      FAILURE. That's a bug and this is a workaround so the
            #      admin page works.
            return "FAILURE"
        elif any([s == "STARTED" for s in status_values]):
            return "STARTED"
        elif all([s == "PENDING" for s in status_values]):
            return "PENDING"
        elif any([s == "SUCCESS" for s in status_values]):
            return "STARTED"
        else:
            raise ValueError("Unexpected report status")


def report_showable(statuses):
    for st in statuses:
        if st['name'] in ['create_stills', 'create_movies']:
            continue
        if st['status'] != 'SUCCESS':
            return False

    return True


def recreate_report(report):
    report_id = report['_id']

    # Reset the report data
    #
    # * Reset all celery id's
    # * Reset all stills and movies
    # * Reset best blast hits
    #
    # XXX: mongodb doesn't allow updating all items in an array. There is an
    #      issue https://jira.mongodb.org/browse/SERVER-1243 for this but it
    #      still unresolved in 2014 (created in 2011).
    #
    # Workaround limitation by resetting the field.
    storage.update(
        'reports',
        {'_id': report_id},
        {'$set': {
            'tasks': [{"name": "blast_pdb", "id": None},
                      {"name": "blast_swissprot_uniprot", "id": None},
                      {"name": "get_reprof_features", "id": None},
                      {"name": "get_esp_features", "id": None},
                      {"name": "get_interpro_features", "id": None},
                      {"name": "get_pisa_features", "id": None},
                      {"name": "get_kmad_features", "id": None},
                      {"name": "get_structure_features", "id": None},
                      {"name": "get_uniprot_features", "id": None},
                      {"name": "get_dbnsfp_features", "id": None},
                      {"name": "get_hssp_features", "id": None},
                      {"name": "create_stills", "id": None},
                      {"name": "create_movies", "id": None}],
            'stills': [],
            'movies': [],
            'model': None}})

    # Remove existing sequences (excluding the user sequence) and features for
    # from the report
    sequences = storage.find('sequences', {'report_id': report_id})
    for sequence in sequences:
        storage.remove('features', {'sequence_id': sequence['_id']})
    storage.remove('sequences', {'report_id': report_id,
                                 'source': {'$ne': 'user'}})

    # Update the created on field
    storage.update('reports', {'_id': report_id},
                   {'$set': {'created_on': datetime.datetime.utcnow()}})

    user_sequence = report['sequence']
    user_position = report['position']
    mutation = report['mutant']
    if 'modeling_method' in report:
        modeling_method = report['modeling_method']
    else:
        modeling_method = "original"

    _log.info(("Recreating report for sequence '{}' with mutation " +
              "'{}' for wildtype '{}' at position '{}'").format(
                  user_sequence[:20] + "...", mutation,
                  user_sequence[user_position - 1: user_position], user_position))

    _log.info("Report id is '{}'".format(report_id))

    _revoke_tasks(report)

    workflow = _get_workflow(report_id, user_sequence, user_position, mutation, modeling_method)
    result = workflow.delay()

    # Update the workflow id in the report
    storage.update('reports', {'_id': report_id},
                   {'$set': {'workflow_id': result.id}})

    _log.info("Workflow celery id is '{}'".format(result.id))

    return report_id


def _create_report(user_sequence_str, user_position, mutation, pdb_ac, uniprot_ac, modeling_method, ip_address):
    _log.info(("Creating report for sequence '{}' with mutation " +
              "'{}' for wildtype '{}' at position '{}'").format(
                  user_sequence_str[:20] + "...", mutation,
                  user_sequence_str[user_position - 1: user_position], user_position))

    # Add the user sequence to the database and create a new report instance.
    report_id = storage.insert('reports', make_report(user_sequence_str, user_position,
                                                      mutation, pdb_ac, uniprot_ac, modeling_method, ip_address))
    user_sequence = make_sequence(None, user_sequence_str, 'user')
    user_sequence['report_id'] = report_id
    storage.insert('sequences', user_sequence)

    _log.info("Report id is '{}'".format(report_id))

    workflow = _get_workflow(report_id, user_sequence_str, user_position, mutation, modeling_method)
    result = workflow.delay()

    # Add the workflow id to the report
    storage.update('reports', {'_id': report_id},
                   {'$set': {'workflow_id': result.id}})

    _log.info("Workflow celery id is '{}'".format(result.id))

    return report_id


def _revoke_tasks(report):
    from hope.application import celery

    if 'tasks' in report:
        for task in report['tasks']:
            if 'id' in task and task['id'] is not None:
                async_result = celery.AsyncResult(task['id'])
                async_result.revoke(terminate=True, signal='KILL')


def _get_workflow(report_id, user_sequence, user_position, mutation, modeling_method):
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
            tasks.blast_pdb.s(report_id, user_sequence, user_position, modeling_method),
            group(
                chord(
                    tasks.get_structure_features.s(report_id, user_sequence,
                                                   user_position),
                    group(
                        tasks.get_hssp_features.s(report_id),
                        tasks.create_stills.s(report_id, user_position, mutation),
                        tasks.create_movies.s(report_id, user_position, mutation)
                    )
                ),
                tasks.get_pisa_features.s(report_id)
            )
        ),
        chord(
            tasks.blast_swissprot_uniprot.s(report_id, user_sequence, user_position),
            group(
                tasks.get_esp_features.s(report_id),
                tasks.get_uniprot_features.s(report_id),
                tasks.get_reprof_features.s(report_id),
                tasks.get_dbnsfp_features.s(report_id)
            )
        ),
        tasks.get_interpro_features.s(report_id, user_sequence),
        tasks.get_kmad_features.s(report_id, user_sequence, user_position, mutation)
    )
    return workflow
