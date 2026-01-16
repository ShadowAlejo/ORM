# repositories/matricula_repo.py
from db.connection import DBConnection

class MatriculaRepo:
    def listar(self):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                SELECT
                    m.estudiante_id,
                    m.curso_id,
                    m.fecha_matricula,
                    m.estado,
                    e.cedula,
                    CONCAT(e.nombres, ' ', e.apellidos) AS estudiante,
                    c.codigo,
                    c.nombre AS curso
                FROM matricula m
                JOIN estudiante e ON e.id = m.estudiante_id
                JOIN curso c ON c.id = m.curso_id
                ORDER BY m.fecha_matricula DESC
            """)
            return cur.fetchall()
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def insert(self, estudiante_id: int, curso_id: int, estado: str = "ACTIVA"):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            # fecha_matricula queda con DEFAULT CURRENT_TIMESTAMP
            cur.execute("""
                INSERT INTO matricula(estudiante_id, curso_id, estado)
                VALUES (?, ?, ?)
            """, (estudiante_id, curso_id, estado))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def update_estado(self, estudiante_id: int, curso_id: int, estado: str):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                UPDATE matricula
                SET estado=?
                WHERE estudiante_id=? AND curso_id=?
            """, (estado, estudiante_id, curso_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()

    def delete(self, estudiante_id: int, curso_id: int):
        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute("""
                DELETE FROM matricula
                WHERE estudiante_id=? AND curso_id=?
            """, (estudiante_id, curso_id))
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try: cur.close()
            except Exception: pass
            cn.close()
