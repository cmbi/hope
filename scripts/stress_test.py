#!/usr/bin/env python3

import argparse
import json
import random
import re
import requests
import time


def parse_sequence_from_fasta(fasta):
    """
    Parses the sequence from fasta formatted text.

    :param fasta: the fasta formatted text
    """
    return ''.join([l for l in fasta.splitlines() if not l.startswith('>')])


def get_current_pdb_ids():
    print("Getting current pdb ids")
    r = requests.get('https://www.rcsb.org/pdb/rest/getCurrent')
    r.raise_for_status()

    regex = re.compile(r'structureId="(.*)"')
    pdb_ids = [m.group(1) for m in regex.finditer(r.text) if m]

    return pdb_ids


def pdb_id_to_sequence(pdb_id):
    print("Converting pdb_id to sequence")
    #url = 'http://www.rcsb.org/pdb/files/fasta.txt?structureIdList={}'.format(pdb_id)
    url = 'https://www.rcsb.org/pdb/download/downloadFastaFiles.do?structureIdList={}&compressionType=uncompressed'.format(pdb_id)
    r = requests.get(url)
    r.raise_for_status()
    return parse_sequence_from_fasta(r.text)


def gen_random_mutation(sequence):
    print("Generating random mutation")
    position = random.randint(1, len(sequence))
    wildtype = sequence[position - 1]
    mutant = wildtype
    while mutant == wildtype:
        mutant = random.choice('ARNDCEQGHILKMOFSTUWYVP')
    return position, mutant


def hope_create(api_url, sequence, position, mutant):
    payload = { 'sequence': sequence, 'position': position, 'mutant': mutant }
    r = requests.post('{}/create/'.format(api_url), data=payload)
    r.raise_for_status()
    return r.json()['id']


def hope_status(api_url, report_id):
    r = requests.get('{}/status/{}'.format(api_url, report_id))
    r.raise_for_status()

    status_tasks = r.json()
    status_tasks = [ts['status'] for ts in status_tasks['statuses']]

    if any(map(lambda v: v == 'FAILURE', status_tasks)): return 'FAILURE'
    if all(map(lambda v: v == 'SUCCESS', status_tasks)): return 'SUCCESS'

    return 'RUNNING'


def hope_render_report(web_url, report_id):
    r = requests.get('{}/report/{}'.format(web_url, report_id))
    r.raise_for_status()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("sequences", type=int)
    parser.add_argument("mutations", type=int)
    parser.add_argument("--api_url", default="http://localhost:5000/api", type=str)
    parser.add_argument("--web_url", default="http://localhost:5000", type=str)
    args = parser.parse_args()

    pdb_ids = get_current_pdb_ids()

    while True:
        # Create reports
        status_reports = {}
        for i in range(args.sequences):
            # Get a random sequence
            pdb_id = random.choice(pdb_ids)
            try:
                sequence = pdb_id_to_sequence(pdb_id)
            except:
                print("Error converting pdb_id to sequence. Skipping")
                continue

            # Start a HOPE job
            print(args.mutations)
            for i in range(args.mutations):
                position, mutant = gen_random_mutation(sequence)
                print("{} - {}{} : ".format(pdb_id, position, mutant), end='')
                try:
                    report_id = hope_create(args.api_url, sequence, position, mutant)
                except Exception as e:
                    print("Error creating report: {}".format(e))
                    continue
                print("{} ".format(report_id))
                status_reports[report_id] = None

        # Check status until all are finished
        done = False
        while not done:
            for report_id, status in status_reports.items():
                status_reports[report_id] = hope_status(args.api_url, report_id)
            done = all(map(lambda v: v != 'RUNNING', status_reports.values()))
            time.sleep(10)

        # Output report statuses and attempt to render
        for report_id, status in status_reports.items():
            print("{} - {} ".format(report_id, status), end='')
            if status == 'SUCCESS':
                try:
                    hope_render_report(args.web_url, report_id)
                    print("render OK")
                except:
                    print("render FAILED")
            else:
                print("")

        time.sleep(10)
