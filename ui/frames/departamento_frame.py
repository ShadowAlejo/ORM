from tkinter import ttk, messagebox
from repositories.departamento_repo import DepartamentoRepo

class DepartamentoFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.repo = DepartamentoRepo()

        form = ttk.Frame(self)
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="ID").grid(row=0, column=0, sticky="w")
        self.id_entry = ttk.Entry(form, width=10)
        self.id_entry.grid(row=0, column=1, padx=5)

        ttk.Label(form, text="Nombre").grid(row=0, column=2, sticky="w")
        self.nombre_entry = ttk.Entry(form, width=30)
        self.nombre_entry.grid(row=0, column=3, padx=5)

        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=10)

        ttk.Button(btns, text="Insert", command=self.insert).pack(side="left")
        ttk.Button(btns, text="Update", command=self.update).pack(side="left", padx=5)
        ttk.Button(btns, text="Delete", command=self.delete).pack(side="left")

        self.tree = ttk.Treeview(self, columns=("id","nombre"), show="headings")
        self.tree.heading("id", text="id")
        self.tree.heading("nombre", text="nombre")
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)  # seleccionar fila [web:565]

        self.load_data()

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for (dep_id, nombre) in self.repo.listar():
            self.tree.insert("", "end", values=(dep_id, nombre))  # insert rows [web:564]

    def on_select(self, _event=None):
        sel = self.tree.selection()
        if not sel:
            return
        values = self.tree.item(sel[0])["values"]  # obtener values [web:565]
        self.id_entry.delete(0, "end")
        self.id_entry.insert(0, values[0])
        self.nombre_entry.delete(0, "end")
        self.nombre_entry.insert(0, values[1])

    def insert(self):
        nombre = self.nombre_entry.get().strip()
        if not nombre:
            messagebox.showwarning("Validación", "Nombre es requerido")
            return
        self.repo.insert(nombre)
        self.load_data()

    def update(self):
        dep_id = self.id_entry.get().strip()
        nombre = self.nombre_entry.get().strip()
        if not dep_id or not nombre:
            messagebox.showwarning("Validación", "ID y Nombre son requeridos")
            return
        self.repo.update(int(dep_id), nombre)
        self.load_data()

    def delete(self):
        dep_id = self.id_entry.get().strip()
        if not dep_id:
            messagebox.showwarning("Validación", "Selecciona un departamento")
            return
        self.repo.delete(int(dep_id))
        self.load_data()
