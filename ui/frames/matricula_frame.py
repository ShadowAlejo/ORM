# ui/frames/matricula_frame.py
from tkinter import ttk, messagebox
from repositories.matricula_repo import MatriculaRepo
from repositories.estudiante_repo import EstudianteRepo
from repositories.curso_repo import CursoRepo

class MatriculaFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.repo = MatriculaRepo()
        self.est_repo = EstudianteRepo()
        self.curso_repo = CursoRepo()

        self.est_map = {}    # label -> estudiante_id
        self.curso_map = {}  # label -> curso_id

        form = ttk.Frame(self)
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Estudiante").grid(row=0, column=0, sticky="w")
        self.est_cb = ttk.Combobox(form, width=40, state="readonly")
        self.est_cb.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(form, text="Curso").grid(row=0, column=2, sticky="w")
        self.curso_cb = ttk.Combobox(form, width=40, state="readonly")
        self.curso_cb.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(form, text="Estado").grid(row=1, column=0, sticky="w")
        self.estado_cb = ttk.Combobox(form, width=20, state="readonly", values=("ACTIVA", "RETIRADA"))
        self.estado_cb.grid(row=1, column=1, padx=5, pady=2)
        self.estado_cb.current(0)

        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=10)

        ttk.Button(btns, text="Insert", command=self.insert).pack(side="left")
        ttk.Button(btns, text="Update (estado)", command=self.update).pack(side="left", padx=5)
        ttk.Button(btns, text="Delete", command=self.delete).pack(side="left")
        ttk.Button(btns, text="Refrescar", command=self.load_data).pack(side="left", padx=5)

        self.tree = ttk.Treeview(
            self,
            columns=("estudiante_id","curso_id","fecha","estado","cedula","estudiante","codigo","curso"),
            show="headings"
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.load_estudiantes()
        self.load_cursos()
        self.load_data()

    def load_estudiantes(self):
        self.est_map.clear()
        vals = []
        for est_id, cedula, nombres, apellidos in self.est_repo.listar_basico():
            label = f"{est_id} - {cedula} - {nombres} {apellidos}"
            self.est_map[label] = est_id
            vals.append(label)
        self.est_cb["values"] = vals
        if vals:
            self.est_cb.current(0)

    def load_cursos(self):
        self.curso_map.clear()
        vals = []
        for curso_id, codigo, nombre in self.curso_repo.listar_basico():
            label = f"{curso_id} - {codigo} - {nombre}"
            self.curso_map[label] = curso_id
            vals.append(label)
        self.curso_cb["values"] = vals
        if vals:
            self.curso_cb.current(0)

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in self.repo.listar():
            self.tree.insert("", "end", values=row)

    def get_estudiante_id(self):
        return self.est_map.get(self.est_cb.get())

    def get_curso_id(self):
        return self.curso_map.get(self.curso_cb.get())

    def on_select(self, _event=None):
        sel = self.tree.selection()
        if not sel:
            return
        values = self.tree.item(sel[0])["values"]

        estudiante_id = values[0]
        curso_id = values[1]
        estado = values[3]

        # set combobox estudiante
        for label, eid in self.est_map.items():
            if eid == estudiante_id:
                self.est_cb.set(label)
                break

        # set combobox curso
        for label, cid in self.curso_map.items():
            if cid == curso_id:
                self.curso_cb.set(label)
                break

        # set estado
        if estado in ("ACTIVA", "RETIRADA"):
            self.estado_cb.set(estado)

    def insert(self):
        est_id = self.get_estudiante_id()
        curso_id = self.get_curso_id()
        estado = self.estado_cb.get()

        if not est_id or not curso_id:
            messagebox.showwarning("Validación", "Selecciona estudiante y curso")
            return

        try:
            self.repo.insert(int(est_id), int(curso_id), estado)
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        est_id = self.get_estudiante_id()
        curso_id = self.get_curso_id()
        estado = self.estado_cb.get()

        if not est_id or not curso_id:
            messagebox.showwarning("Validación", "Selecciona estudiante y curso")
            return

        try:
            self.repo.update_estado(int(est_id), int(curso_id), estado)
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        est_id = self.get_estudiante_id()
        curso_id = self.get_curso_id()

        if not est_id or not curso_id:
            messagebox.showwarning("Validación", "Selecciona estudiante y curso")
            return

        if not messagebox.askyesno("Confirmar", "¿Eliminar matrícula?"):
            return

        try:
            self.repo.delete(int(est_id), int(curso_id))
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", str(e))
