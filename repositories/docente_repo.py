# repositories/docente_repo.py
from db.connection import DBConnection

class DocenteRepo:

    def listar_basico(self):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("SELECT id, nombres, apellidos FROM docente ORDER BY id")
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
                SELECT id, cedula, nombres, apellidos, email, depto_id
                FROM docente
                ORDER BY id
            """)
            return cur.fetchall()
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def insert(self, cedula, nombres, apellidos, email, depto_id):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                INSERT INTO docente(cedula, nombres, apellidos, email, depto_id)
                VALUES (?, ?, ?, ?, ?)
            """, (cedula, nombres, apellidos, email, depto_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def update(self, doc_id, cedula, nombres, apellidos, email, depto_id):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                UPDATE docente
                SET cedula=?, nombres=?, apellidos=?, email=?, depto_id=?
                WHERE id=?
            """, (cedula, nombres, apellidos, email, depto_id, doc_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def delete(self, doc_id):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("DELETE FROM docente WHERE id=?", (doc_id,))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()
