# ui/frames/curso_frame.py
from tkinter import ttk, messagebox
from repositories.curso_repo import CursoRepo
from repositories.docente_repo import DocenteRepo

class CursoFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.repo = CursoRepo()
        self.doc_repo = DocenteRepo()
        self.doc_map = {}  # label -> docente_id (o None)

        form = ttk.Frame(self)
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="ID").grid(row=0, column=0, sticky="w")
        self.id_entry = ttk.Entry(form, width=10)
        self.id_entry.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(form, text="Código").grid(row=0, column=2, sticky="w")
        self.codigo_entry = ttk.Entry(form, width=20)
        self.codigo_entry.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(form, text="Nombre").grid(row=1, column=0, sticky="w")
        self.nombre_entry = ttk.Entry(form, width=35)
        self.nombre_entry.grid(row=1, column=1, padx=5, pady=2)

        ttk.Label(form, text="Créditos").grid(row=1, column=2, sticky="w")
        self.creditos_entry = ttk.Entry(form, width=10)
        self.creditos_entry.grid(row=1, column=3, padx=5, pady=2)

        ttk.Label(form, text="Docente").grid(row=2, column=0, sticky="w")
        self.doc_cb = ttk.Combobox(form, width=32, state="readonly")
        self.doc_cb.grid(row=2, column=1, padx=5, pady=2)

        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=10)

        ttk.Button(btns, text="Insert", command=self.insert).pack(side="left")
        ttk.Button(btns, text="Update", command=self.update).pack(side="left", padx=5)
        ttk.Button(btns, text="Delete", command=self.delete).pack(side="left")
        ttk.Button(btns, text="Limpiar", command=self.clear_form).pack(side="left", padx=5)
        ttk.Button(btns, text="Refrescar", command=self.load_data).pack(side="left")

        self.tree = ttk.Treeview(
            self,
            columns=("id","codigo","nombre","creditos","docente_id"),
            show="headings"
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.load_docentes()
        self.load_data()

    def load_docentes(self):
        self.doc_map.clear()
        values = []

        none_label = "(Sin docente)"
        self.doc_map[none_label] = None
        values.append(none_label)

        # DocenteRepo.listar() devuelve: (id, cedula, nombres, apellidos, email, depto_id)
        for doc_id, cedula, nombres, apellidos, email, depto_id in self.doc_repo.listar():
            label = f"{doc_id} - {nombres} {apellidos}"
            self.doc_map[label] = doc_id
            values.append(label)

        self.doc_cb["values"] = values
        self.doc_cb.current(0)

        self.doc_cb["values"] = values  # cargar combobox [web:600]
        self.doc_cb.current(0)

    def get_docente_id(self):
        key = self.doc_cb.get()
        return self.doc_map.get(key)

    def clear_form(self):
        for e in (self.id_entry, self.codigo_entry, self.nombre_entry, self.creditos_entry):
            e.delete(0, "end")
        if self.doc_cb["values"]:
            self.doc_cb.current(0)

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in self.repo.listar():
            self.tree.insert("", "end", values=row)

    def on_select(self, _event=None):
        sel = self.tree.selection()
        if not sel:
            return
        values = self.tree.item(sel[0])["values"]

        self.clear_form()
        self.id_entry.insert(0, values[0])
        self.codigo_entry.insert(0, values[1])
        self.nombre_entry.insert(0, values[2])
        self.creditos_entry.insert(0, values[3])

        docente_id = values[4]
        # set combobox según docente_id (o None)
        for label, did in self.doc_map.items():
            if did == docente_id:
                self.doc_cb.set(label)
                break

    def insert(self):
        codigo = self.codigo_entry.get().strip()
        nombre = self.nombre_entry.get().strip()
        creditos_txt = self.creditos_entry.get().strip()
        docente_id = self.get_docente_id()  # puede ser None

        if not codigo or not nombre or not creditos_txt:
            messagebox.showwarning("Validación", "Código, nombre y créditos son requeridos")
            return

        try:
            creditos = int(creditos_txt)
            if creditos <= 0:
                raise ValueError("Créditos debe ser > 0")

            self.repo.insert(codigo, nombre, creditos, docente_id)
            self.load_data()
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        curso_id_txt = self.id_entry.get().strip()
        if not curso_id_txt:
            messagebox.showwarning("Validación", "Selecciona un curso (ID)")
            return

        codigo = self.codigo_entry.get().strip()
        nombre = self.nombre_entry.get().strip()
        creditos_txt = self.creditos_entry.get().strip()
        docente_id = self.get_docente_id()

        if not codigo or not nombre or not creditos_txt:
            messagebox.showwarning("Validación", "Código, nombre y créditos son requeridos")
            return

        try:
            creditos = int(creditos_txt)
            if creditos <= 0:
                raise ValueError("Créditos debe ser > 0")

            self.repo.update(int(curso_id_txt), codigo, nombre, creditos, docente_id)
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        curso_id_txt = self.id_entry.get().strip()
        if not curso_id_txt:
            messagebox.showwarning("Validación", "Selecciona un curso (ID)")
            return

        if not messagebox.askyesno("Confirmar", "¿Eliminar curso?"):
            return

        try:
            self.repo.delete(int(curso_id_txt))
            self.load_data()
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))
