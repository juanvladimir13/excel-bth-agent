# -*- coding: utf-8 -*-
from .postgres import Postgres

# Queries are now using %s placeholders to prevent SQL injection.
GET_STUDENT_ID_BY_REGISTRO = """
SELECT m.id
FROM estudiante.estudiante es INNER JOIN estudiante.matricula m on
es.id = m.estudiante_id
WHERE m.gestion = 2025 and es.registro = '%s' and m.soft_delete is false;
"""

UPDATE_BOLETIN_3T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET ser3=%s, saber3=%s, hacer3=%s, decidir3=%s, autoevaluacion3=%s, promedio3=%s
WHERE matricula_id=%s AND materia_curso_especialidad_docente_id=%s;
"""

UPDATE_BOLETIN_PROMEDIO_3T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET promedio_decimal3=%s
WHERE matricula_id=%s AND materia_curso_especialidad_docente_id=%s;
"""

UPDATE_BOLETIN_PROMEDIO_3T_PROMEDIADO = """
UPDATE registro.boletin_centralizador
SET promedio_decimal3=%s
WHERE matricula_id=%s;
"""


class DatabaseManager:
    def __init__(self):
        self.db = Postgres()

    def _get_matricula(self, cursor, registro):
        cursor.execute(GET_STUDENT_ID_BY_REGISTRO, (registro,))
        row = cursor.fetchone()
        return row[0] if row else 0

    def get_matricula(self, registro):
        matricula_id = 0
        try:
            with self.db.connect() as conn:
                with conn.cursor() as cur:
                    matricula_id = self._get_matricula(cur, registro)
        except Exception as e:
            print(f"Error in get_matricula: {e}")
        return matricula_id

    def update_materia(self, estudiantes, materia_docente_id):
        try:
            with self.db.connect() as conn:
                with conn.cursor() as cur:
                    for estudiante in estudiantes:
                        matricula_id = self._get_matricula(cur, estudiante[
                            'registro'])
                        if matricula_id:
                            params = (
                                estudiante['ser'],
                                estudiante['saber'],
                                estudiante['hacer'],
                                estudiante['decidir'],
                                estudiante['autoevaluacion'],
                                estudiante['promedio'],
                                matricula_id,
                                materia_docente_id
                            )
                            cur.execute(UPDATE_BOLETIN_3T, params)
                conn.commit()
        except Exception as e:
            print(f"Error during bulk update in update_materia: {e}")

    def update_promedio_decimal_materia(self, estudiantes, materia_docente_id):
        try:
            with self.db.connect() as conn:
                with conn.cursor() as cur:
                    for estudiante in estudiantes:
                        matricula_id = self._get_matricula(
                            cur,
                            estudiante['registro']
                        )
                        if matricula_id:
                            params = (
                                estudiante['promedio_decimal'],
                                matricula_id,
                                materia_docente_id
                            )
                            cur.execute(UPDATE_BOLETIN_PROMEDIO_3T, params)
                conn.commit()
        except Exception as e:
            print(f"Error during bulk update in update_materia: {e}")

    def update_promedio_decimal_materia_promediado(self, estudiantes):
        try:
            with self.db.connect() as conn:
                with conn.cursor() as cur:
                    for estudiante in estudiantes:
                        matricula_id = self._get_matricula(
                            cur,
                            estudiante['registro']
                        )
                        if matricula_id:
                            params = (
                                estudiante['promedio_decimal'],
                                matricula_id
                            )
                            cur.execute(UPDATE_BOLETIN_PROMEDIO_3T_PROMEDIADO, params)
                conn.commit()
        except Exception as e:
            print(f"Error during bulk update in update_materia: {e}")
