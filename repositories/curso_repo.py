# repositories/curso_repo.py
from db.connection import DBConnection

class CursoRepo:
    def listar_basico(self):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("SELECT id, codigo, nombre FROM curso ORDER BY id")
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
                SELECT id, codigo, nombre, creditos, docente_id
                FROM curso
                ORDER BY id
            """)
            return cur.fetchall()
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def insert(self, codigo, nombre, creditos, docente_id):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                INSERT INTO curso(codigo, nombre, creditos, docente_id)
                VALUES (?, ?, ?, ?)
            """, (codigo, nombre, creditos, docente_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def update(self, curso_id, codigo, nombre, creditos, docente_id):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                UPDATE curso
                SET codigo=?, nombre=?, creditos=?, docente_id=?
                WHERE id=?
            """, (codigo, nombre, creditos, docente_id, curso_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def delete(self, curso_id):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("DELETE FROM curso WHERE id=?", (curso_id,))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()
