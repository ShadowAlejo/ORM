# orm/metadata.py
from dataclasses import fields, is_dataclass

class EntityMeta:
    def __init__(self, table: str, columns: dict, pk_fields: list[str]):
        self.table = table
        self.columns = columns          # attr_name -> column_name
        self.pk_fields = pk_fields      # lista de attrs PK

def get_entity_meta(cls) -> EntityMeta:
    if not is_dataclass(cls):
        raise TypeError("Entity must be a dataclass")

    table = getattr(cls, "__table__", cls.__name__.lower())
    cols = {}
    pks = []

    for f in fields(cls):
        md = dict(f.metadata)
        col_name = md.get("column", f.name)
        cols[f.name] = col_name
        if md.get("pk"):
            pks.append(f.name)

    return EntityMeta(table=table, columns=cols, pk_fields=pks)
