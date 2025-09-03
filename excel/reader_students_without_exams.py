# -*- coding: utf-8 -*-
import csv

from openpyxl import load_workbook

from .excel_examen import ExcelExamen


class ReaderStudentWithoutExam(ExcelExamen):
    def __init__(self, filename):
        super().__init__(filename)
        self.row_start_saber = 0
        self.col_start_saber = 0
        self.row_start_hacer = 0
        self.col_start_hacer = 0
        self.row_start_student = 0
        self.col_start_student = 0

        self.themes_saber = []
        self.themes_hacer = []
        self.students = []

    def set_saber_row(self, row_start, col_start):
        self.row_start_saber = row_start
        self.col_start_saber = col_start

    def set_hacer_row(self, row_start, col_start):
        self.row_start_hacer = row_start
        self.col_start_hacer = col_start

    def set_student_row(self, row_start, col_start):
        self.row_start_student = row_start
        self.col_start_student = col_start

    def set_workbooks_sheet(self, index):
        self.ws = self.wb[self.sheets[index]]

    def workbooks_sheet_size(self):
        return len(self.sheets)

    def load_themes_saber(self):
        colIncrement = self.col_start_saber
        while (self.ws.cell(self.row_start_saber,
                            colIncrement).value is not None):
            self.themes_saber.append(
                self.ws.cell(self.row_start_saber, colIncrement).value)
            colIncrement = colIncrement + 1

    def load_students(self):
        rowIncrement = self.row_start_student
        while (self.ws.cell(rowIncrement,
                            self.col_start_student).value is not None):
            self.students.append(
                self.ws.cell(rowIncrement, self.col_start_student).value)
            rowIncrement = rowIncrement + 1

    def read_note_theme(self, colTheme, themeName):
        #
        students = []
        rowIncrement = self.row_start_student
        while (self.ws.cell(rowIncrement, colTheme).value is not None):
            value = self.ws.cell(rowIncrement, colTheme).value
            if value < 26:
                student_fullname = self.students[
                    rowIncrement - self.row_start_student]
                status = 'Sin nota' if value == 1 else 'Baja nota'
                students.append({
                    'estudiante': student_fullname,
                    'estado': status
                })
            rowIncrement = rowIncrement + 1

        fieldnames = ['estudiante', 'estado']
        with open('./data/' + themeName + '.csv', mode='w', newline='',
                  encoding='utf-8') as csvfile:
            csvwriter = csv.DictWriter(csvfile, fieldnames=fieldnames)
            csvwriter.writeheader()
            for student in students:
                csvwriter.writerow(student)

    def get_students_void(self):
        self.load_themes_saber()
        self.load_students()
        i = 0
        columnTheme = self.col_start_saber
        while i < len(self.themes_saber):
            self.read_note_theme(columnTheme + i, self.themes_saber[i])
            i = i + 1

    def write_rows(self, filename, rows):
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
