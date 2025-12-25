# -*- coding: utf-8 -*-
from excel.reader_centralizador_trimestral import procesar_centralizadores, \
    procesar_promedio_decimal_materia
from excel.reader_students_without_exams import generar_student_void_test

procesar_centralizadores(7)
procesar_promedio_decimal_materia(5)
generar_student_void_test(3)
