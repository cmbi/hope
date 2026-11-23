from typing import Optional, Any

from hope.services.helpers.cache import cache_manager as cm

from pymongo import MongoClient
from pymongo.errors import AutoReconnect


class DbNsfpClient:
    def __init__(self, uri: Optional[str] = None, db_name: Optional[str] = None):

        self._uri = uri
        self._db_name = db_name

    @property
    def uri(self):
        return self._host

    @uri.setter
    def uri(self, value):
        self._uri = value

    @property
    def db_name(self):
        return self._db_name

    @db_name.setter
    def db_name(self, value):
        self._db_name = value

    @cm.cache()
    def get_metarnn_records_for(self, uniprot_ac: str) -> list[dict[str, Any]]:
        connection = MongoClient(self._uri)
        db = connection[self._db_name]

        return [dict(r) for r in db["metarnn"].find({"uniprot_ac": uniprot_ac})]


dbnsfp = DbNsfpClient()
