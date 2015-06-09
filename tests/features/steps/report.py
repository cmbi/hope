import difflib
import json
import textwrap
import time

from behave import given, then, when
from nose.tools import eq_, ok_
from pyquery import PyQuery as pq

from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider


@given("the pdb id '{pdb_id}'")
def step_pdb_id(context, pdb_id):
    context.sequence = WhatifSequenceProvider.get_sequence(pdb_id)


@given("the uniprot id '{uniprot_id}'")
def step_uniprot_id(context, uniprot_id):
    context.sequence = UniprotSequenceProvider.get_sequence(uniprot_id)


@given("the mutation '{mutation}'")
def step_mutation(context, mutation):
    context.wildtype = mutation[0]
    context.position = int(mutation[1:-1])
    context.mutant = mutation[-1]

    assert context.wildtype.isalpha()
    assert context.mutant.isalpha()
    eq_(context.sequence[context.position - 1], context.wildtype)


@when('the report is created')
def step_create_report(context):
    assert hasattr(context, 'sequence')
    assert hasattr(context, 'wildtype')
    assert hasattr(context, 'position')
    assert hasattr(context, 'mutant')

    assert context.position < len(context.sequence)

    payload = {
        'sequence': context.sequence,
        'position': context.position,
        'mutant': context.mutant,
    }
    r = context.app.post('api/create/', data=payload)
    context.report_id = json.loads(r.data)['id']

    # Wait until the report has been created.
    while True:
        r = context.app.get('/api/status/{}/'.format(context.report_id))
        statuses = json.loads(r.data)['statuses']
        status_values = [ts['status'] for ts in statuses]

        ok_('FAILURE' not in status_values and 'REVOKED' not in status_values)

        if any(map(lambda s: s in ['FAILURE', 'REVOKED'], status_values)):
            assert False
        elif all(map(lambda s: s == 'SUCCESS', status_values)):
            break
        else:
            time.sleep(5)

    # Get the result and compare
    r = context.app.get('/report/{}'.format(context.report_id))
    context.doc = pq(r.data)


@then("the section '{section}' should contain")
def step_section_contains(context, section):
    section_pq = _get_section(context.doc, section)
    c = ' '.join(section_pq.text().split())
    e = ' '.join(context.text.split())

    # Remove the header from the output
    c = c[len(section) + 1:]

    if c != e:
        cw = textwrap.wrap(c, 79)
        ew = textwrap.wrap(e, 79)
        diff = difflib.ndiff(ew, cw)
        diff_lines = u'\n'.join(diff).encode('utf-8')
        ok_(False, 'See diff below:\n' + diff_lines)


@then("the section '{section}' is not included")
def step_section_not_included(context, section):
    section_pq = _get_section(context.doc, section)
    c = ' '.join(section_pq.text().split())
    # Remove the header from the output
    c = c[len(section) + 1:]
    eq_(c, '')


def _get_section(doc, section_name):
    section_pq = doc('section').filter(
        lambda i, this: pq(this).find('h3').filter(
            lambda i, this: pq(this).text() == section_name))
    return section_pq
