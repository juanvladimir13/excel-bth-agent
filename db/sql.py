UPDATE_BOLETIN_1T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET ser1=%s, saber1=%s, hacer1=%s, decidir1=%s, autoevaluacion1=%s, promedio1=%s
WHERE matricula_id=%s AND materia_curso_especialidad_docente_id=%s;
"""

UPDATE_BOLETIN_2T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET ser2=%s, saber2=%s, hacer2=%s, decidir2=%s, autoevaluacion2=%s, promedio2=%s
WHERE matricula_id=%s AND materia_curso_especialidad_docente_id=%s;
"""

UPDATE_BOLETIN_PROMEDIO_1T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET promedio_decimal1=%s
WHERE matricula_id=%s AND materia_curso_especialidad_docente_id=%s;
"""

UPDATE_BOLETIN_PROMEDIO_2T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET promedio_decimal2=%s
WHERE matricula_id=%s AND materia_curso_especialidad_docente_id=%s;
"""
