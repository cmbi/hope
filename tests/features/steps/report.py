import json
import time

from behave import given, then, when
from nose.tools import eq_
from pyquery import PyQuery as pq

from hope.domain.sequence.providers.whatif import WhatifSequenceProvider


@given("the pdb id '{pdb_id}'")
def step_pdb_id(context, pdb_id):
    context.pdb_id = pdb_id


@given("the mutation '{mutation}'")
def step_mutation(context, mutation):
    context.wildtype = mutation[0]
    context.position = int(mutation[1:-1])
    context.mutant = mutation[-1]
    assert context.wildtype.isalpha()
    assert context.mutant.isalpha()


@when('the report is created')
def step_create_report(context):
    assert hasattr(context, 'pdb_id')
    sequence = WhatifSequenceProvider.get_sequence(context.pdb_id)

    assert hasattr(context, 'wildtype')
    assert hasattr(context, 'position')
    assert hasattr(context, 'mutant')

    assert context.position < len(sequence)

    payload = {
        'sequence': sequence,
        'position': context.position,
        'mutant': context.mutant,
    }
    r = context.app.post('api/create/', data=payload)
    context.report_id = json.loads(r.data)['id']


@then("the report section '{section}' should contain")
def step_report_section_contains(context, section):
    assert hasattr(context, 'report_id')

    # Wait until the report has been created.
    while True:
        r = context.app.get('/api/status/{}/'.format(context.report_id))
        statuses = json.loads(r.data)['statuses']
        status_values = [ts['status'] for ts in statuses]

        if any(map(lambda s: s in ['FAILURE', 'REVOKED'], status_values)):
            assert False
        elif all(map(lambda s: s == 'SUCCESS', status_values)):
            break
        else:
            time.sleep(5)

    # Get the result and compare
    r = context.app.get('/report/{}'.format(context.report_id))
    doc = pq(r.data)

    section = doc('section').filter(
        lambda i, this: pq(this).find('h3').filter(
            lambda i, this: pq(this).text() == section))

    text = ' '.join(map(lambda p: ' '.join(p.text.split()),
                    section.children('p')))
    expected = ' '.join(context.text.split())
    eq_(text, expected)
