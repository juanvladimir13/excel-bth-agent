# -*- coding: utf-8 -*-
import configparser
import psycopg2
from contextlib import contextmanager


class Postgres:
    def __init__(self):
        config = configparser.ConfigParser()
        config.read('./config/database.ini')
        self.db_params = dict(config['database'])
        self.db_params['connect_timeout'] = 13

    @contextmanager
    def connect(self):
        """A context manager for a database connection."""
        conn = None
        try:
            conn = psycopg2.connect(**self.db_params)
            yield conn
        except psycopg2.Error as e:
            print(f"Error while connecting or operating on PostgreSQL: {e}")
            # Depending on desired error handling, you might want to re-raise the exception
            # raise e
        finally:
            if conn:
                conn.close()
