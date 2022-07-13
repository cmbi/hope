import logging
from time import sleep

from bson.codec_options import TypeRegistry, CodecOptions, DEFAULT_CODEC_OPTIONS, TypeCodec
from bson.objectid import ObjectId
from pymongo import MongoClient, ASCENDING
from pymongo.errors import AutoReconnect

from hope.domain.factory import make_sequence


_log = logging.getLogger(__name__)


class Gateway(object):
    @classmethod
    def insert_sequence(cls, accession_code, source, report_id, chain=None):
        from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
        from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
        if source == 'yasara' or source == 'pdb' or source == 'alphafold-human':
            raw_sequence = WhatifSequenceProvider.get_sequence(accession_code, chain)
        elif source == 'swissprot' or source == 'uniprot':
            raw_sequence = UniprotSequenceProvider.get_sequence(accession_code)
        else:
            raise ValueError("Unexpected sequence source '{}'".format(source))

        sequence = make_sequence(accession_code, raw_sequence, source)
        sequence['report_id'] = report_id
        return storage.insert('sequences', sequence)

    @classmethod
    def insert_features(cls, features, source, report_id):
        if len(features) == 0:
            return

        # Get the sequence id
        sequence = storage.find_one(
            'sequences', {'source': source, 'report_id': ObjectId(report_id)})

        if sequence is None:
            raise Exception("'{}' sequence with report id {} not found".format(
                            source, report_id))

        # Set the sequence id on each feature
        for f in features:
            f.update({'sequence_id': sequence['_id']})

        return storage.insert('features', features)


def _is_many(value):
    return isinstance(value, list)


def wait_for_reconnect(method):
    "workaround to the connection pool pausing"

    def inner_reconnect(*args, **kwargs):

        while True:
            try:
                return method(*args, **kwargs)

            except AutoReconnect as e:

                sleep(1.0)
                _log.debug(f"reconnecting after {e} ..")
                continue

    return inner_reconnect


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

        _log.debug("Connecting to '{}'".format(self.uri))
        self._client = MongoClient(self._uri)
        assert self._client is not None
        self._db = self._client[self._db_name]
        assert self._db is not None

        from hope.models import AminoAcidTransform
        self._codec_options = CodecOptions(type_registry=TypeRegistry([AminoAcidTransform()]))

        self.db['sequences'].create_index([('report_id', ASCENDING)])
        self.db['features'].create_index([('sequence_id', ASCENDING)])

    @wait_for_reconnect
    def insert(self, collection, value):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        if _is_many(value):
            result = self._db.get_collection(collection, codec_options=self._codec_options).insert_many(value)
            return result.inserted_ids
        else:
            result = self._db.get_collection(collection, codec_options=self._codec_options).insert_one(value)
            return result.inserted_id

    @wait_for_reconnect
    def update(self, collection_name, selector, options, **kwargs):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.debug("Updating document in '{}'".format(collection_name))
        return self._db.get_collection(collection_name, codec_options=self._codec_options).update_one(selector, options, **kwargs)

    @wait_for_reconnect
    def remove(self, collection, spec_or_id=None):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.debug("Removing documents from '{}'".format(collection))
        if _is_many(spec_or_id):
            return self._db.get_collection(collection, codec_options=self._codec_options).delete_many(spec_or_id)

        elif spec_or_id is not None:
            return self._db.get_collection(collection, codec_options=self._codec_options).delete_one(spec_or_id)

    @wait_for_reconnect
    def aggregate(self, collection, stages):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.debug("Aggregating documents in '{}'".format(collection))
        cursor = self._db.get_collection(collection, codec_options=self._codec_options).aggregate(stages)
        return [d for d in cursor]

    @wait_for_reconnect
    def find(self, collection, selector):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.debug("Querying documents in '{}'".format(collection))
        cursor = self._db.get_collection(collection, codec_options=self._codec_options).find(selector)
        return [d for d in cursor]

    @wait_for_reconnect
    def find_one(self, collection, selector):
        if self._db is None:
            raise Exception("Not connected to storage. Did you call connect()?")

        _log.debug("Querying single document in '{}'".format(collection))
        return self._db.get_collection(collection, codec_options=self._codec_options).find_one(selector)


storage = Storage()
