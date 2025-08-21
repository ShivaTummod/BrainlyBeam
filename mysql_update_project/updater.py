import re
from typing import Dict, Iterable, Tuple, Optional, List, Any
from contextlib import contextmanager
from mysql.connector import Error
from db import get_connection

VALID_TABLE = re.compile(r"^[A-Za-z0-9_]+$")

@contextmanager
def db_connection():
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def _validate_table(table: str) -> str:
    if not VALID_TABLE.match(table):
        raise ValueError("Invalid table name. Use letters, numbers, and underscores only.")
    return f"`{table}`"

def _coerce_values(values: Iterable[str]) -> List[Any]:
    out = []
    for v in values:
        # basic type coercion: int, float, else string
        try:
            if v.isdigit() or (v.startswith('-') and v[1:].isdigit()):
                out.append(int(v))
                continue
            out.append(float(v))
        except Exception:
            out.append(v)
    return out

def safe_update(
    table: str,
    data: Dict[str, Any],
    where: Optional[str] = None,
    params: Optional[Iterable[Any]] = None,
    dry_run: bool = False
) -> Tuple[int, str, List[Any]]:
    """
    Build a parameterized UPDATE using a dict of column->value.
    Returns (rowcount, sql, parameters).
    """
    qtable = _validate_table(table)
    if not data:
        raise ValueError("No columns provided in data.")

    set_parts = [f"`{col}`=%s" for col in data.keys()]
    sql = f"UPDATE {qtable} SET " + ", ".join(set_parts)
    parameters: List[Any] = list(data.values())

    if where:
        sql += f" WHERE {where}"
        if params:
            parameters.extend(params)

    if dry_run:
        return 0, sql, parameters

    with db_connection() as conn:
        cur = conn.cursor()
        cur.execute(sql, parameters)
        return cur.rowcount, sql, parameters

def raw_update(
    table: str,
    set_clause: str,
    where: Optional[str] = None,
    params: Optional[Iterable[Any]] = None,
    dry_run: bool = False
) -> Tuple[int, str, List[Any]]:
    """
    Execute a raw SET clause (still parameterized with %s placeholders).
    Returns (rowcount, sql, parameters).
    """
    qtable = _validate_table(table)
    if not set_clause:
        raise ValueError("set_clause cannot be empty.")

    sql = f"UPDATE {qtable} SET {set_clause}"
    parameters: List[Any] = list(params or [])

    if where:
        sql += f" WHERE {where}"

    if dry_run:
        return 0, sql, parameters

    with db_connection() as conn:
        cur = conn.cursor()
        cur.execute(sql, parameters)
        return cur.rowcount, sql, parameters

def init_db_from_file(path: str) -> None:
    """Run the SQL file to create/seed objects."""
    with open(path, 'r', encoding='utf-8') as f:
        sql_script = f.read()

    with db_connection() as conn:
        cur = conn.cursor()
        for statement in filter(None, [s.strip() for s in sql_script.split(';')]):
            if statement:
                cur.execute(statement)
