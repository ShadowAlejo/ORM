from repositories.estudiante_repo import EstudianteRepo
from repositories.curso_repo import CursoRepo
from repositories.matricula_repo import MatriculaRepo
from model.matricula import Matricula

class MatriculaService:
    def __init__(self):
        self.estudiantes = EstudianteRepo()
        self.cursos = CursoRepo()
        self.matriculas = MatriculaRepo()

    def matricular(self, estudiante_id: int, curso_id: int):
        if self.estudiantes.get(estudiante_id) is None:
            raise ValueError("Estudiante no existe")
        if self.cursos.get(curso_id) is None:
            raise ValueError("Curso no existe")
        if self.matriculas.get(estudiante_id, curso_id) is not None:
            raise ValueError("Ya existe matrícula")

        return self.matriculas.create(Matricula(estudiante_id=estudiante_id, curso_id=curso_id))
