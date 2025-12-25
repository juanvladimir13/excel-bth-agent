# -*- coding: utf-8 -*-
import configparser
import csv

from openpyxl import load_workbook

from .excel import Excel


class ReaderStudentWithoutExam(Excel):
    def __init__(self, filename: str):
        super().__init__(filename)

        config = configparser.ConfigParser()
        config.read('./config/puntaje.ini')

        self.row_saber = config.getint('puntaje', 'row_saber')
        self.col_saber = config.getint('puntaje', 'col_saber')
        self.row_hacer = config.getint('puntaje', 'row_hacer')
        self.col_hacer = config.getint('puntaje', 'col_hacer')
        self.row_student = config.getint('puntaje', 'row_student')
        self.col_student = config.getint('puntaje', 'col_student')

        self.themes_saber = []
        self.themes_hacer = []
        self.students = []

    def load_themes_saber(self):
        colIncrement = self.col_saber
        while (self.ws.cell(self.row_saber,
                            colIncrement).value is not None):
            self.themes_saber.append(
                self.ws.cell(self.row_saber, colIncrement).value)
            colIncrement = colIncrement + 1

    def load_students(self):
        rowIncrement = self.row_student
        while (self.ws.cell(rowIncrement,
                            self.col_student).value is not None):
            self.students.append(
                self.ws.cell(rowIncrement, self.col_student).value)
            rowIncrement = rowIncrement + 1

    def read_note_theme(self, col_theme: int, theme_name: str):
        students = []
        rowIncrement = self.row_student
        while (self.ws.cell(rowIncrement, col_theme).value is not None):
            value = self.ws.cell(rowIncrement, col_theme).value
            if value < 26:
                student_fullname = self.students[
                    rowIncrement - self.row_student]
                status = 'Sin nota' if value == 1 else 'Baja nota'
                students.append({
                    'estudiante': student_fullname,
                    'estado': status
                })
            rowIncrement = rowIncrement + 1

        fieldnames = ['estudiante', 'estado']
        with open('./data/' + theme_name + '.csv', mode='w', newline='',
                  encoding='utf-8') as csvfile:
            csvwriter = csv.DictWriter(csvfile, fieldnames=fieldnames)
            csvwriter.writeheader()
            for student in students:
                csvwriter.writerow(student)

    def get_students_void(self):
        self.load_themes_saber()
        self.load_students()
        i = 0
        columnTheme = self.col_saber
        while i < len(self.themes_saber):
            self.read_note_theme(columnTheme + i, self.themes_saber[i])
            i = i + 1

    def write_rows(self, filename: str, rows):
        self.wb = load_workbook(filename='template')
        self.wb.encoding = 'utf-8'
        self.ws = self.wb['Hoja1']

        row_index = 6
        for row in rows:
            self.ws.cell(row=row_index, column=2, value=row[0])
            self.ws.cell(row=row_index, column=3, value=row[1])
            self.ws.cell(row=row_index, column=4, value=row[2])
            self.ws.cell(row=row_index, column=5, value=row[3])
            self.ws.cell(row=row_index, column=6, value=row[4])
            self.ws.cell(row=row_index, column=7, value=row[5])
            self.ws.cell(row=row_index, column=8, value=row[6])
            self.ws.cell(row=row_index, column=9, value=row[7])
            row_index = row_index + 1
        self.wb.save(filename=filename)


def generar_student_void_test(sheet_index: int = 3):
    reader = ReaderStudentWithoutExam('./data/registro-pedagogico-6D.xlsm')
    reader.set_workbooks_sheet(sheet_index)
    reader.get_students_void()
