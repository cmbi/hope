#!/usr/bin/env python

import logging
from typing import List, TextIO
import os
import sys
from tempfile import mkstemp
import gzip
import csv
from argparse import ArgumentParser
import subprocess
from pymongo import MongoClient, ASCENDING, TEXT

arg_parser = ArgumentParser(description="fill a postgresql database with metaRNN scores from dbNSFP files")
arg_parser.add_argument("dbnsfp_files", nargs="+", help="dbNSFP tsv tables")
arg_parser.add_argument("--uri", help="mongodb uri", default="mongodb://localhost")


_log = logging.getLogger(__name__)

DBNAME = "dbnsfp"
COLLECTIONNAME = "metarnn"


def create_indexed_database(mongo_uri: str):

    client = MongoClient(mongo_uri)
    db = client[DBNAME]

    db[COLLECTIONNAME].create_index([("uniprot_ac", TEXT)])
    db[COLLECTIONNAME].create_index([("uniprot_ac", TEXT), ("aapos", TEXT), ("aaalt", TEXT)])


def create_field_file(output_path: str):
    with open(output_path, 'wt') as output_file:
        output_file.write("[aaref]\ntype=str\n")
        output_file.write("[aaalt]\ntype=str\n")
        output_file.write("[aapos]\ntype=int\n")
        output_file.write("[uniprot_ac]\ntype=str\n")
        output_file.write("[score]\ntype=float\n")


def open_file(path: str) -> TextIO:

    if path.endswith("gz"):
        return gzip.open(path, 'rt')
    else:
        return open(path, 'rt')


def create_metarnn_csv(tsv_paths: List[str], output_path: str):

    with open(output_path, 'wt') as output_file:

        w = csv.writer(output_file, delimiter=',')

        # header
        w.writerow(["aaref", "aaalt", "aapos", "uniprot_ac", "score"])

        for tsv_path in tsv_paths:

            _log.info(f"reading {tsv_path}")

            with open_file(tsv_path) as tsv_file:
                r = csv.reader(tsv_file, delimiter='\t')

                header = next(r)

                aaref_column_index = header.index("aaref")
                aaalt_column_index = header.index("aaalt")
                aapos_column_index = header.index("aapos")
                ac_column_index = header.index("Uniprot_acc")
                metarnn_column_index = header.index("MetaRNN_score")

                for row in r:
                    aaref = row[aaref_column_index]
                    aaalt = row[aaalt_column_index]
                    aapositions = row[aapos_column_index].split(';')
                    acs = row[ac_column_index].split(';')
                    metarnn_scores = row[metarnn_column_index].split(';')

                    for index, ac in enumerate(acs):
                        aapos = aapositions[index]
                        metarnn_score = metarnn_scores[index]

                        if ac !='.' and aapos != '.' and metarnn_score != '.':
                            w.writerow([aaref, aaalt, aapos, ac, metarnn_score])


if __name__ == "__main__":

    logging.basicConfig(stream=sys.stdout, level=logging.INFO)

    args = arg_parser.parse_args()

    create_indexed_database(args.uri)

    csv_file, csv_path = mkstemp()
    ff_file, ff_path = mkstemp()

    os.close(csv_file)
    os.close(ff_file)

    try:
        create_metarnn_csv(args.dbnsfp_files, csv_path)
        create_field_file(ff_path)

        subprocess.call(["pymongoimport", "--delimiter", ",",
                         "--host", args.uri,
                         "--database", DBNAME, "--collection", COLLECTIONNAME,
                         "--fieldfile", ff_path, csv_path])
    finally:
        os.remove(csv_path)
        os.remove(ff_path)

