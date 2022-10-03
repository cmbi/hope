from typing import Optional

import psycopg2


class DbNsfpClient:
    def __init__(self,
                 host: Optional[str] = None,
                 database: Optional[str] = None,
                 user: Optional[str] = None,
                 password: Optional[str] = None):

        self._host = host
        self._database = database
        self._user = user
        self._password = password

        self._connection = None

    def connect(self):
        self._connection = psycopg2.connect(host=self._host,
                                            database=self._database,
                                            user=self._user,
                                            password=self._password)

    @property
    def host(self):
        return self._host

    @host.setter
    def host(self, value):
        self._host = value

    @property
    def database(self):
        return self._database

    @database.setter
    def database(self, value):
        self._database = value

    @property
    def user(self):
        return self._user

    @user.setter
    def user(self, value):
        self._user = value

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, value):
        self._password = value

    def get_metarnn_rows_for(self, uniprot_ac: str):
        with self._connection.cursor() as cursor:
            cursor.execute(f"select aapos, aaalt, score from metarnn where uniprot_ac='{uniprot_ac}';")
            return cursor.fetchall()


dbnsfp = DbNsfpClient()
