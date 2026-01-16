# ui/frames/docente_frame.py
from tkinter import ttk, messagebox
from repositories.docente_repo import DocenteRepo
from repositories.departamento_repo import DepartamentoRepo

class DocenteFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.repo = DocenteRepo()
        self.depto_repo = DepartamentoRepo()
        self.depto_map = {}  # "id - nombre" -> id

        form = ttk.Frame(self)
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="ID").grid(row=0, column=0, sticky="w")
        self.id_entry = ttk.Entry(form, width=10)
        self.id_entry.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(form, text="Cédula").grid(row=0, column=2, sticky="w")
        self.cedula_entry = ttk.Entry(form, width=20)
        self.cedula_entry.grid(row=0, column=3, padx=5, pady=2)

        ttk.Label(form, text="Nombres").grid(row=1, column=0, sticky="w")
        self.nombres_entry = ttk.Entry(form, width=30)
        self.nombres_entry.grid(row=1, column=1, padx=5, pady=2)

        ttk.Label(form, text="Apellidos").grid(row=1, column=2, sticky="w")
        self.apellidos_entry = ttk.Entry(form, width=30)
        self.apellidos_entry.grid(row=1, column=3, padx=5, pady=2)

        ttk.Label(form, text="Email").grid(row=2, column=0, sticky="w")
        self.email_entry = ttk.Entry(form, width=30)
        self.email_entry.grid(row=2, column=1, padx=5, pady=2)

        ttk.Label(form, text="Departamento").grid(row=2, column=2, sticky="w")
        self.depto_cb = ttk.Combobox(form, width=28, state="readonly")
        self.depto_cb.grid(row=2, column=3, padx=5, pady=2)

        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=10)

        ttk.Button(btns, text="Insert", command=self.insert).pack(side="left")
        ttk.Button(btns, text="Update", command=self.update).pack(side="left", padx=5)
        ttk.Button(btns, text="Delete", command=self.delete).pack(side="left")
        ttk.Button(btns, text="Limpiar", command=self.clear_form).pack(side="left", padx=5)
        ttk.Button(btns, text="Refrescar", command=self.load_data).pack(side="left")

        self.tree = ttk.Treeview(
            self,
            columns=("id","cedula","nombres","apellidos","email","depto_id"),
            show="headings"
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.load_departamentos()
        self.load_data()

    def load_departamentos(self):
        self.depto_map.clear()
        values = []
        for dep_id, nombre in self.depto_repo.listar():
            label = f"{dep_id} - {nombre}"
            self.depto_map[label] = dep_id
            values.append(label)
        self.depto_cb["values"] = values  # cargar values del combobox [web:600]
        if values:
            self.depto_cb.current(0)

    def get_depto_id(self):
        key = self.depto_cb.get()
        if not key:
            return None
        return self.depto_map.get(key)

    def clear_form(self):
        for e in (self.id_entry, self.cedula_entry, self.nombres_entry, self.apellidos_entry, self.email_entry):
            e.delete(0, "end")
        if self.depto_cb["values"]:
            self.depto_cb.current(0)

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
        self.cedula_entry.insert(0, values[1])
        self.nombres_entry.insert(0, values[2])
        self.apellidos_entry.insert(0, values[3])
        if values[4] is not None:
            self.email_entry.insert(0, values[4])

        # seleccionar depto_id en combobox
        depto_id = values[5]
        for label, did in self.depto_map.items():
            if did == depto_id:
                self.depto_cb.set(label)  # set valor mostrado [web:600]
                break

    def insert(self):
        cedula = self.cedula_entry.get().strip()
        nombres = self.nombres_entry.get().strip()
        apellidos = self.apellidos_entry.get().strip()
        email = self.email_entry.get().strip() or None
        depto_id = self.get_depto_id()

        if not cedula or not nombres or not apellidos or not depto_id:
            messagebox.showwarning("Validación", "Cédula, nombres, apellidos y departamento son requeridos")
            return

        try:
            self.repo.insert(cedula, nombres, apellidos, email, int(depto_id))
            self.load_data()
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        doc_id_txt = self.id_entry.get().strip()
        if not doc_id_txt:
            messagebox.showwarning("Validación", "Selecciona un docente (ID)")
            return

        cedula = self.cedula_entry.get().strip()
        nombres = self.nombres_entry.get().strip()
        apellidos = self.apellidos_entry.get().strip()
        email = self.email_entry.get().strip() or None
        depto_id = self.get_depto_id()

        if not cedula or not nombres or not apellidos or not depto_id:
            messagebox.showwarning("Validación", "Cédula, nombres, apellidos y departamento son requeridos")
            return

        try:
            self.repo.update(int(doc_id_txt), cedula, nombres, apellidos, email, int(depto_id))
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        doc_id_txt = self.id_entry.get().strip()
        if not doc_id_txt:
            messagebox.showwarning("Validación", "Selecciona un docente (ID)")
            return

        if not messagebox.askyesno("Confirmar", "¿Eliminar docente?"):
            return

        try:
            self.repo.delete(int(doc_id_txt))
            self.load_data()
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))
