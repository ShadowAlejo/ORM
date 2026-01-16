# orm/sql_generator.py
def qmarks(n: int) -> str:
    return ", ".join(["?"] * n)

def build_insert(table: str, cols: list[str]) -> str:
    return f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({qmarks(len(cols))})"

def build_select_by_pk(table: str, pk_cols: list[str], select_cols: list[str]) -> str:
    where = " AND ".join([f"{c} = ?" for c in pk_cols])
    return f"SELECT {', '.join(select_cols)} FROM {table} WHERE {where}"

def build_update_by_pk(table: str, set_cols: list[str], pk_cols: list[str]) -> str:
    set_part = ", ".join([f"{c} = ?" for c in set_cols])
    where = " AND ".join([f"{c} = ?" for c in pk_cols])
    return f"UPDATE {table} SET {set_part} WHERE {where}"

def build_delete_by_pk(table: str, pk_cols: list[str]) -> str:
    where = " AND ".join([f"{c} = ?" for c in pk_cols])
    return f"DELETE FROM {table} WHERE {where}"
