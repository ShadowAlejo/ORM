# ui/frames/estudiante_frame.py
import datetime as dt
from tkinter import ttk, messagebox

from repositories.estudiante_repo import EstudianteRepo

class EstudianteFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.repo = EstudianteRepo()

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

        ttk.Label(form, text="Nacimiento (YYYY-MM-DD)").grid(row=2, column=2, sticky="w")
        self.fecha_entry = ttk.Entry(form, width=20)
        self.fecha_entry.grid(row=2, column=3, padx=5, pady=2)

        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=10)

        ttk.Button(btns, text="Insert", command=self.insert).pack(side="left")
        ttk.Button(btns, text="Update", command=self.update).pack(side="left", padx=5)
        ttk.Button(btns, text="Delete", command=self.delete).pack(side="left")
        ttk.Button(btns, text="Limpiar", command=self.clear_form).pack(side="left", padx=5)
        ttk.Button(btns, text="Refrescar", command=self.load_data).pack(side="left")

        self.tree = ttk.Treeview(
            self,
            columns=("id","cedula","nombres","apellidos","email","fecha_nacimiento"),
            show="headings"
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)  # obtener fila seleccionada [web:565]

        self.load_data()

    def parse_fecha(self):
        txt = self.fecha_entry.get().strip()
        if not txt:
            return None
        try:
            return dt.date.fromisoformat(txt)
        except ValueError:
            raise ValueError("Formato de fecha inválido. Usa YYYY-MM-DD")

    def clear_form(self):
        for e in (self.id_entry, self.cedula_entry, self.nombres_entry, self.apellidos_entry, self.email_entry, self.fecha_entry):
            e.delete(0, "end")

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for row in self.repo.listar():
            # row = (id, cedula, nombres, apellidos, email, fecha_nacimiento)
            self.tree.insert("", "end", values=row)

    def on_select(self, _event=None):
        sel = self.tree.selection()
        if not sel:
            return
        values = self.tree.item(sel[0])["values"]  # values de la fila [web:565]

        self.clear_form()
        self.id_entry.insert(0, values[0])
        self.cedula_entry.insert(0, values[1])
        self.nombres_entry.insert(0, values[2])
        self.apellidos_entry.insert(0, values[3])
        if values[4] is not None:
            self.email_entry.insert(0, values[4])
        if values[5] is not None:
            self.fecha_entry.insert(0, str(values[5]))

    def insert(self):
        cedula = self.cedula_entry.get().strip()
        nombres = self.nombres_entry.get().strip()
        apellidos = self.apellidos_entry.get().strip()
        email = self.email_entry.get().strip() or None

        if not cedula or not nombres or not apellidos:
            messagebox.showwarning("Validación", "Cédula, nombres y apellidos son requeridos")
            return

        try:
            fecha = self.parse_fecha()
            self.repo.insert(cedula, nombres, apellidos, email, fecha)
            self.load_data()
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        est_id_txt = self.id_entry.get().strip()
        if not est_id_txt:
            messagebox.showwarning("Validación", "Selecciona un estudiante (ID)")
            return

        cedula = self.cedula_entry.get().strip()
        nombres = self.nombres_entry.get().strip()
        apellidos = self.apellidos_entry.get().strip()
        email = self.email_entry.get().strip() or None

        if not cedula or not nombres or not apellidos:
            messagebox.showwarning("Validación", "Cédula, nombres y apellidos son requeridos")
            return

        try:
            fecha = self.parse_fecha()
            self.repo.update(int(est_id_txt), cedula, nombres, apellidos, email, fecha)
            self.load_data()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        est_id_txt = self.id_entry.get().strip()
        if not est_id_txt:
            messagebox.showwarning("Validación", "Selecciona un estudiante (ID)")
            return

        if not messagebox.askyesno("Confirmar", "¿Eliminar estudiante?"):
            return

        try:
            self.repo.delete(int(est_id_txt))
            self.load_data()
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", str(e))
