# -*- coding: utf-8 -*-
from .postgres import Postgres

GET_STUDENT_ID_BY_REGISTRO = """
SELECT m.id
FROM estudiante.estudiante es INNER JOIN estudiante.matricula m on
es.id = m.estudiante_id
WHERE m.gestion = 2025 and es.registro='{}';
"""

UPDATE_BOLETIN_1T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET ser1={}, saber1={}, hacer1={}, decidir1={}, autoevaluacion1={}, promedio1={}
WHERE matricula_id={} AND materia_curso_especialidad_docente_id={};
"""

UPDATE_BOLETIN_2T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET ser2={}, saber2={}, hacer2={}, decidir2={}, autoevaluacion2={}, promedio2={}
WHERE matricula_id = {} AND materia_curso_especialidad_docente_id = {};
"""

UPDATE_BOLETIN_3T = """
UPDATE registro.boletin_centralizador_materia_estudiante
SET ser3={}, saber3= {}, hacer3={}, decidir3={}, autoevaluacion3={}, promedio3={}
WHERE matricula_id={} AND materia_curso_especialidad_docente_id={};
"""


class DatabaseManager(Postgres):
    def __init__(self):
        super().__init__()

    def get_matricula(self, registro):
        if hasattr(self, 'conn') is False:
            print('Error while connecting to PostgreSQL')
            return None

        self.cur.execute(GET_STUDENT_ID_BY_REGISTRO.format(registro))
        row = self.cur.fetchone()
        matricula_id = 0 if row is None else row[0]
        return matricula_id

    def update_materia(self, estudiantes, materia_docente_id):
        for estudiante in estudiantes:
            matricula_id = self.get_matricula(estudiante['registro'])
            if matricula_id:
                try:
                    query = UPDATE_BOLETIN_2T.format(
                        estudiante['ser'],
                        estudiante['saber'],
                        estudiante['hacer'],
                        estudiante['decidir'],
                        estudiante['autoevaluacion'],
                        estudiante['promedio'],
                        matricula_id,
                        materia_docente_id
                    )

                    self.cur.execute(query)
                except Exception as e:
                    print(e)
                    print('Exception: Update to database')
        self.conn.commit()
        self.cur.close()
