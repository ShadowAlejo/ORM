import tkinter as tk
from tkinter import ttk

from ui.frames.departamento_frame import DepartamentoFrame
from ui.frames.estudiante_frame import EstudianteFrame
from ui.frames.docente_frame import DocenteFrame
from ui.frames.curso_frame import CursoFrame
from ui.frames.matricula_frame import MatriculaFrame

class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MiniORM - Laboratorio 2")
        self.root.geometry("1000x600")

        self.notebook = ttk.Notebook(self.root)  # tabs [web:358]
        self.notebook.pack(expand=True, fill="both")

        self._build_tabs()

    def _build_tabs(self):
        self.notebook.add(DepartamentoFrame(self.notebook), text="Departamento")
        self.notebook.add(EstudianteFrame(self.notebook), text="Estudiante")
        self.notebook.add(DocenteFrame(self.notebook), text="Docente")
        self.notebook.add(CursoFrame(self.notebook), text="Curso")
        self.notebook.add(MatriculaFrame(self.notebook), text="Matrícula")

    def run(self):
        self.root.mainloop()
