import logging

from pymongo import MongoClient

from hope.domain.models import Sequence
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.sequence.providers.mrs import MrsSequenceProvider
from hope.domain.sequence.providers.whatif import WhatifSequenceProvider


_log = logging.getLogger(__name__)


# TODO: Index things so they are super fast. But do this last. and timeit.
# TODO: Write an isconnected() decorator
# TODO: The Gatway uses the storage in this module. Is it the same one as
#       configured? It feels like a global now :s

class Gateway(object):
    @classmethod
    def insert_sequence(cls, accession_code, source, report_id):
        # TODO: Make factory for sequence provider
        # TODO: Or should the sequence providers be @classmethods?
        if source == 'mrs' or source == 'pdb':
            sequence_provider = MrsSequenceProvider()
        elif source == 'yasara':
            sequence_provider = WhatifSequenceProvider()
        elif source == 'swissprot' or source == 'uniprot':
            sequence_provider = UniprotSequenceProvider()
        else:
            raise ValueError("Unexpected sequence source '{}'".format(source))

        raw_sequence = sequence_provider.get_sequence(accession_code)
        sequence = Sequence(accession_code, raw_sequence, source, [])
        sequence_id = storage.insert('sequences', sequence._asdict())
        storage.update('reports', {'_id': report_id},
                       {'$push': {'sequences': sequence_id}})

    @classmethod
    def insert_features(cls, features, source, report_id):
        if len(features) == 0:
            return

        feature_ids = storage.insert('features', features)

        report = storage.find_one('reports', {'_id': report_id})
        assert len(report['sequences']) != 0
        for sequence_id in report['sequences']:
            sequence = storage.find_one('sequences', {'_id': sequence_id})
            if sequence['source'] == source:
                break
        else:
            raise Exception("Sequence not found for '{}' for report '{}".format(
                source, report_id))
        storage.update('sequences', {'_id': sequence['_id']},
                       {'$push': {'features': {'$each': feature_ids}}})


class Storage(object):
    def __init__(self, uri=None, db_name=None):
        self._db = None
        self._db_name = db_name
        self._client = None
        self._uri = uri

        if self._uri is not None and self._db_name is not None:
            self.connect()
            assert self._db is not None

    @property
    def db(self):
        if self._db is None:
            self.connect()
            assert self._db is not None
        return self._db

    @property
    def db_name(self):
        return self._db_name

    @db_name.setter
    def db_name(self, db_name):
        self._db_name = db_name

    @property
    def uri(self):
        return self._uri

    @uri.setter
    def uri(self, uri):
        self._uri = uri

    def connect(self):
        if self.uri is None or self._db_name is None:
            raise Exception("Storage hasn't been configured")

        _log.info("Connecting to '{}'".format(self.uri))
        self._client = MongoClient(self._uri)
        assert self._client is not None
        self._db = self._client[self._db_name]
        assert self._db is not None

    def insert(self, collection, documents):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        if len(documents) == 0:
            raise ValueError("Document list is empty. Nothing to insert.")

        _log.info("Inserting documents into '{}'".format(collection))
        return self._db[collection].insert(documents)

    def update(self, collection, selector, options):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.info("Updating document in '{}'".format(collection))
        return self._db[collection].update(selector, options)

    def remove(self, collection, spec_or_id=None):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.info("Removing documents from '{}'".format(collection))
        return self._db[collection].remove(spec_or_id)

    def find(self, collection, selector):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.info("Querying documents in '{}'".format(collection))
        cursor = self._db[collection].find(selector)
        return [d for d in cursor]

    def find_one(self, collection, selector):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.info("Querying single document in '{}'".format(collection))
        return self._db[collection].find_one(selector)


storage = Storage()
