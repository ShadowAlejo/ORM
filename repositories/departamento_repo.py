from db.connection import DBConnection

class DepartamentoRepo:
    def listar(self):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("SELECT id, nombre FROM departamento ORDER BY id")
            return cur.fetchall()
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def insert(self, nombre: str):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("INSERT INTO departamento(nombre) VALUES (?)", (nombre,))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def update(self, dep_id: int, nombre: str):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("UPDATE departamento SET nombre=? WHERE id=?", (nombre, dep_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def delete(self, dep_id: int):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("DELETE FROM departamento WHERE id=?", (dep_id,))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()
