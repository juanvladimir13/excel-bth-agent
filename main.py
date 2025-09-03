# -*- coding: utf-8 -*-
from excel.reader_centralizador_trimestral import ReaderCentralizadorTrimestral
from excel.reader_students_without_exams import ReaderStudentWithoutExam
from db.queries import DatabaseManager
from utils.helpers import list_files


def procesar_centralizadores(index_sheet, path_folder='./data/'):
    filenames = list_files(path_folder)
    for filename in filenames:
        reader = ReaderCentralizadorTrimestral(filename)
        reader.set_workbooks_sheet(index_sheet)
        reader.load_students_valid()
        materia_docente_id = reader.load_materia_docente()
        estudiantes = reader.get_students()
        db = DatabaseManager()
        db.update_materia(estudiantes, materia_docente_id)


def generar_student_void_test():
    reader = ReaderStudentWithoutExam('./data/registro-pedagogico-6D.xlsm', 7,
                                      11, 7, 13, 15, 3)
    #reader = ReaderStudentWithoutExam('./data/registro-pedagogico-6D.xlsm')
    reader.set_saber_row(7, 11)
    reader.set_hacer_row(7, 13)
    reader.set_student_row(15, 3)
    reader.set_workbooks_sheet(3)
    reader.get_students_void()


procesar_centralizadores(index_sheet=5)
