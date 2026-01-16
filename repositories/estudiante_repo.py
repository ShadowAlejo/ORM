# repositories/estudiante_repo.py
from db.connection import DBConnection

class EstudianteRepo:

    def listar_basico(self):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("SELECT id, cedula, nombres, apellidos FROM estudiante ORDER BY id")
            return cur.fetchall()
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def listar(self):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                SELECT id, cedula, nombres, apellidos, email, fecha_nacimiento
                FROM estudiante
                ORDER BY id
            """)
            return cur.fetchall()
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def insert(self, cedula, nombres, apellidos, email, fecha_nacimiento):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                INSERT INTO estudiante(cedula, nombres, apellidos, email, fecha_nacimiento)
                VALUES (?, ?, ?, ?, ?)
            """, (cedula, nombres, apellidos, email, fecha_nacimiento))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def update(self, est_id, cedula, nombres, apellidos, email, fecha_nacimiento):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                UPDATE estudiante
                SET cedula=?, nombres=?, apellidos=?, email=?, fecha_nacimiento=?
                WHERE id=?
            """, (cedula, nombres, apellidos, email, fecha_nacimiento, est_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def delete(self, est_id):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("DELETE FROM estudiante WHERE id=?", (est_id,))  # tupla 1 elemento [web:223]
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()
