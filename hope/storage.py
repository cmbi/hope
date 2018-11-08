import logging

from bson.objectid import ObjectId
from pymongo import MongoClient, ASCENDING

from hope.domain.factory import make_sequence


_log = logging.getLogger(__name__)


class Gateway(object):
    @classmethod
    def insert_sequence(cls, accession_code, source, report_id):
        from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
        from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
        if source == 'yasara' or source == 'pdb':
            raw_sequence = WhatifSequenceProvider.get_sequence(accession_code)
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
            raise Exception("'{}' sequence with id {} not found".format(
                            source, report_id))

        # Set the sequence id on each feature
        for f in features:
            f.update({'sequence_id': sequence['_id']})

        return storage.insert('features', features)


class Storage(object):
    def __init__(self, uri=None, db_name=None):
        self._db_name = db_name
        self._uri = uri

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

    def get_db(self):
        if self.uri is None or self._db_name is None:
            raise Exception("Storage hasn't been configured")

        _log.debug("Connecting to '{}'".format(self.uri))
        client = MongoClient(self._uri)
        assert client is not None
        db = client[self._db_name]
        assert db is not None

        from hope.models import AminoAcidTransform
        db.add_son_manipulator(AminoAcidTransform())

        db['sequences'].create_index([('report_id', ASCENDING)])
        db['features'].create_index([('sequence_id', ASCENDING)])

        return db

    def insert(self, collection, documents):
        if len(documents) == 0:
            raise ValueError("Document list is empty. Nothing to insert.")

        _log.debug("Inserting {} documents into '{}'".format(len(documents),
                                                            collection))
        return self.get_db()[collection].insert(documents)

    def update(self, collection, selector, options, **kwargs):
        _log.debug("Updating document in '{}'".format(collection))
        return self.get_db()[collection].update(selector, options, **kwargs)

    def remove(self, collection, spec_or_id=None):
        _log.debug("Removing documents from '{}'".format(collection))
        return self.get_db()[collection].remove(spec_or_id)

    def aggregate(self, collection, stages):
        _log.debug("Aggregating documents in '{}'".format(collection))
        cursor = self.get_db()[collection].aggregate(stages)
        return [d for d in cursor]

    def find(self, collection, selector):
        _log.debug("Querying documents in '{}'".format(collection))
        cursor = self.get_db()[collection].find(selector)
        return [d for d in cursor]

    def find_one(self, collection, selector):
        _log.debug("Querying single document in '{}'".format(collection))
        return self.get_db()[collection].find_one(selector)


storage = Storage()
