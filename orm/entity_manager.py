# orm/entity_manager.py
from db.connection import DBConnection
from orm.metadata import get_entity_meta
from orm.sql_generator import (
    build_insert, build_select_by_pk, build_update_by_pk, build_delete_by_pk
)
from orm.row_mapper import obj_to_columns_values, row_to_obj

class EntityManager:
    def save(self, obj):
        meta = get_entity_meta(obj.__class__)

        # Inserta sin PK autogenerada si la PK es "generated"
        # (en tu caso: tablas con id AUTO_INCREMENT)
        cols, vals = obj_to_columns_values(obj, meta, include_pk=False)

        sql = build_insert(meta.table, cols)

        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute(sql, vals)  # parámetros con ? [web:154]
            cn.commit()

            # recuperar id generado (si aplica)
            if len(meta.pk_fields) == 1 and meta.pk_fields[0] == "id":
                obj.id = cur.lastrowid  # lastrowid existe en cursor [web:197]
            return obj
        except Exception:
            cn.rollback()
            raise
        finally:
            try:
                cur.close()
            except Exception:
                pass
            cn.close()

    def find_by_pk(self, cls, *pk_values):
        meta = get_entity_meta(cls)

        select_attrs = list(meta.columns.keys())
        select_cols = [meta.columns[a] for a in select_attrs]
        pk_cols = [meta.columns[a] for a in meta.pk_fields]

        sql = build_select_by_pk(meta.table, pk_cols, select_cols)

        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute(sql, pk_values)  # placeholders ? [web:200]
            row = cur.fetchone()
            if not row:
                return None
            return row_to_obj(cls, meta, row, select_attrs)
        finally:
            try:
                cur.close()
            except Exception:
                pass
            cn.close()

    def update(self, obj):
        meta = get_entity_meta(obj.__class__)

        set_attrs = [a for a in meta.columns.keys() if a not in meta.pk_fields]
        set_cols = [meta.columns[a] for a in set_attrs]
        pk_cols = [meta.columns[a] for a in meta.pk_fields]

        sql = build_update_by_pk(meta.table, set_cols, pk_cols)

        set_vals = [getattr(obj, a) for a in set_attrs]
        pk_vals = [getattr(obj, a) for a in meta.pk_fields]
        params = set_vals + pk_vals

        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute(sql, params)
            cn.commit()
            return obj
        except Exception:
            cn.rollback()
            raise
        finally:
            try:
                cur.close()
            except Exception:
                pass
            cn.close()

    def delete(self, obj):
        meta = get_entity_meta(obj.__class__)
        pk_cols = [meta.columns[a] for a in meta.pk_fields]
        pk_vals = [getattr(obj, a) for a in meta.pk_fields]

        sql = build_delete_by_pk(meta.table, pk_cols)

        cn = DBConnection.get_connection()
        try:
            cur = cn.cursor()
            cur.execute(sql, pk_vals)
            cn.commit()
        except Exception:
            cn.rollback()
            raise
        finally:
            try:
                cur.close()
            except Exception:
                pass
            cn.close()
