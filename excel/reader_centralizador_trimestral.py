# -*- coding: utf-8 -*-
import configparser
import math
import re

from db.queries import DatabaseManager
from .excel import Excel
from utils.helpers import list_files


class ReaderCentralizadorTrimestral(Excel):

    def __init__(self, filename: str):
        super().__init__(filename, data_only=True)
        config = configparser.ConfigParser()
        config.read('./config/centralizador.ini')

        self.row_start = config.getint('centralizador', 'row_start')
        self.col_registro = config.getint('centralizador', 'col_registro')
        self.col_ser = config.getint('centralizador', 'col_ser')
        self.col_saber = config.getint('centralizador', 'col_saber')
        self.col_hacer = config.getint('centralizador', 'col_hacer')
        self.col_decidir = config.getint('centralizador', 'col_decidir')
        self.col_ae = config.getint('centralizador', 'col_ae')
        self.col_promedio_decimal = config.getint('centralizador',
                                                  'col_promedio_decimal')
        self.col_materia = config.getint('centralizador', 'col_materia')
        self.row_materia = config.getint('centralizador', 'row_materia')
        self.students = []

    def get_students(self):
        return self.students

    def is_validate_data(self, *args):
        return all(isinstance(arg, (int, float)) for arg in args)

    def load_students_valid(self):
        self.students = []
        row_index = self.row_start

        while True:
            registro = self.ws.cell(row_index, self.col_registro).value
            if registro is None or registro == '':
                print('No hay registro, Fin ...')
                break

            if not isinstance(registro, int):
                registro = int(registro)

            ser = self.ws.cell(row_index, self.col_ser).value
            saber = self.ws.cell(row_index, self.col_saber).value
            hacer = self.ws.cell(row_index, self.col_hacer).value
            decidir = self.ws.cell(row_index, self.col_decidir).value
            ae = self.ws.cell(row_index, self.col_ae).value
            promedio_decimal = self.ws.cell(row_index,
                                            self.col_promedio_decimal).value

            if self.is_validate_data(ser, saber, hacer, decidir, ae,
                                     promedio_decimal):
                round_ser = math.floor(ser + 0.5)
                round_saber = math.floor(saber + 0.5)
                round_hacer = math.floor(hacer + 0.5)
                round_decidir = math.floor(decidir + 0.5)
                round_promedio = round_ser + round_saber + round_hacer + round_decidir + ae
                self.students.append(
                    {
                        'registro': registro,
                        'ser': round_ser,
                        'saber': round_saber,
                        'hacer': round_hacer,
                        'decidir': round_decidir,
                        'autoevaluacion': ae,
                        'promedio': round_promedio,
                        'promedio_decimal': promedio_decimal
                    }
                )
            else:
                print('Valores no validos', registro, ser, saber, hacer,
                      decidir, ae)
            row_index += 1

    def load_materia_docente(self):
        cell_value = self.ws.cell(self.row_materia, self.col_materia).value
        if cell_value:
            match = re.search(r'^\d+', str(cell_value).strip())
            if match:
                docenteId = int(match.group())
                print('Docente:', docenteId)
                return docenteId
        return 0

    def load_students_valid_promedio_decimal(self):
        self.students = []
        row_index = self.row_start

        while True:
            registro = self.ws.cell(row_index, self.col_registro).value
            if registro is None or registro == '':
                print('No hay registro, Fin ...')
                break

            if not isinstance(registro, int):
                registro = int(registro)

            promedio_decimal = self.ws.cell(row_index,
                                            self.col_promedio_decimal).value
            if self.is_validate_data(promedio_decimal):
                self.students.append(
                    {
                        'registro': registro,
                        'promedio_decimal': promedio_decimal
                    }
                )
            else:
                print('Valores no validos', registro, promedio_decimal)
            row_index += 1


def procesar_centralizadores(index_sheet: int, path_folder: str = './data/'):
    filenames = list_files(path_folder)
    for filename in filenames:
        reader = ReaderCentralizadorTrimestral(filename)
        reader.set_workbooks_sheet(index_sheet)
        reader.load_students_valid()
        materia_docente_id = reader.load_materia_docente()
        estudiantes = reader.get_students()
        db = DatabaseManager()
        db.update_materia(estudiantes, materia_docente_id)


def procesar_promedio_decimal_materia(index_sheet, path_folder='./data/'):
    filenames = list_files(path_folder)
    for filename in filenames:
        reader = ReaderCentralizadorTrimestral(filename)
        reader.set_workbooks_sheet(index_sheet)
        materia_docente_id = reader.load_materia_docente()
        reader.load_students_valid_promedio_decimal()
        estudiantes = reader.get_students()
        db = DatabaseManager()
        db.update_promedio_decimal_materia(estudiantes, materia_docente_id)
        db.update_promedio_decimal_materia_promediado(estudiantes)
