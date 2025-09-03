# -*- coding: utf-8 -*-
import configparser

import psycopg2
from psycopg2 import Error


class Postgres:
    def __init__(self):
        config = configparser.ConfigParser()
        config.read('./config/database.ini')
        try:
            self.conn = psycopg2.connect(
                dbname=config['database']['dbname'],
                user=config['database']['user'],
                password=config['database']['password'],
                host=config['database']['host'],
                port=config['database']['port'],
                connect_timeout=13
            )

            self.cur = self.conn.cursor()
        except Error as e:
            print(f"Error while connecting to PostgreSQL: {e}")
