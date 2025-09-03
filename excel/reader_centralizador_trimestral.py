# -*- coding: utf-8 -*-
import configparser
import re
import math

import warnings

from .excel_centralizador import ExcelCentralizador

warnings.filterwarnings(
    "ignore",
    category=UserWarning,
    module="openpyxl"
)


class ReaderCentralizadorTrimestral(ExcelCentralizador):

    def __init__(self, filename):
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
        self.col_promedio = config.getint('centralizador', 'col_promedio')
        self.col_materia = config.getint('centralizador', 'col_materia')
        self.row_materia = config.getint('centralizador', 'row_materia')
        self.students = []

    def get_students(self):
        return self.students

    def is_validate_data(self, ser, saber, hacer, decidir, ae, col_promedio):
        if isinstance(ser, (int, float)) and isinstance(saber, (
            int, float)) and isinstance(hacer, (int, float)) and \
            isinstance(decidir, (int, float)) and isinstance(ae, (
            int, float)) and isinstance(col_promedio,
                                        (int, float)):
            return True
        return False

    def load_students_valid(self):
        self.students = []
        row_index = self.row_start
        registro = self.ws.cell(row_index, self.col_registro).value
        ser = self.ws.cell(row_index, self.col_ser).value
        saber = self.ws.cell(row_index, self.col_saber).value
        hacer = self.ws.cell(row_index, self.col_hacer).value
        decidir = self.ws.cell(row_index, self.col_decidir).value
        ae = self.ws.cell(row_index, self.col_ae).value
        promedio = self.ws.cell(row_index, self.col_promedio).value

        while registro is not None:
            if self.is_validate_data(ser, saber, hacer, decidir, ae, promedio):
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
                        'promedio': round_promedio
                    }
                )

            row_index += 1
            registro = self.ws.cell(row_index, self.col_registro).value
            ser = self.ws.cell(row_index, self.col_ser).value
            saber = self.ws.cell(row_index, self.col_saber).value
            hacer = self.ws.cell(row_index, self.col_hacer).value
            decidir = self.ws.cell(row_index, self.col_decidir).value
            ae = self.ws.cell(row_index, self.col_ae).value
            promedio = self.ws.cell(row_index, self.col_promedio).value

    def load_materia_docente(self):

        cell_value = self.ws.cell(self.row_materia, self.col_materia).value
        if cell_value is None or cell_value == '':
            return 0
        match = re.search(r'\d+', cell_value)
        if match:
            return int(match.group())
        else:
            return 0
