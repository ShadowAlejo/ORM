# orm/row_mapper.py
from dataclasses import fields

def obj_to_columns_values(obj, meta, *, include_pk: bool = True):
    cols = []
    vals = []
    for f in fields(obj):
        attr = f.name
        if (not include_pk) and (attr in meta.pk_fields):
            continue
        cols.append(meta.columns[attr])
        vals.append(getattr(obj, attr))
    return cols, vals

def row_to_obj(cls, meta, row: tuple, select_attrs: list[str]):
    kwargs = {}
    for i, attr in enumerate(select_attrs):
        kwargs[attr] = row[i]
    return cls(**kwargs)
