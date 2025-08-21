import argparse
from typing import Dict, List
from updater import safe_update, raw_update, init_db_from_file
from updater import _coerce_values  # reuse helper for CLI parsing

def parse_key_values(s: str) -> Dict[str, str]:
    # format: a=1,b=two,c=3.5
    out = {}
    for pair in s.split(','):
        if not pair.strip():
            continue
        if '=' not in pair:
            raise ValueError(f"Invalid pair '{pair}'. Expected key=value.")
        k, v = pair.split('=', 1)
        out[k.strip()] = v.strip()
    return out

def main():
    parser = argparse.ArgumentParser(description="MySQL updater CLI (parameterized SQL).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init-db", help="Run sample.sql to create demo table and seed data.")
    p_init.add_argument("--file", default="sample.sql", help="SQL file to execute (default: sample.sql)")

    p_safe = sub.add_parser("update", help="Safe mode: structured data -> parameterized SQL")
    p_safe.add_argument("table", help="Table to update")
    p_safe.add_argument("--data", required=True, help="Comma-separated key=value pairs, e.g. name=Rahul,age=29")
    p_safe.add_argument("--where", default=None, help="WHERE clause with %s placeholders, e.g. id=%s")
    p_safe.add_argument("--params", nargs="*", default=None, help="Values for the WHERE placeholders (space-separated)")
    p_safe.add_argument("--dry-run", action="store_true", help="Print SQL and params without executing")

    p_raw = sub.add_parser("update-raw", help="Raw SET clause (still parameterized)")
    p_raw.add_argument("table", help="Table to update")
    p_raw.add_argument("--set", dest="set_clause", required=True, help="SET clause, e.g. email=%s, age=%s")
    p_raw.add_argument("--where", default=None, help="WHERE clause with %s placeholders")
    p_raw.add_argument("--params", nargs="*", default=None, help="Values for the placeholders (space-separated)")
    p_raw.add_argument("--dry-run", action="store_true", help="Print SQL and params without executing")

    args = parser.parse_args()

    if args.cmd == "init-db":
        init_db_from_file(args.file)
        print("Initialized demo table and data.")

    elif args.cmd == "update":
        data = parse_key_values(args.data)
        params = _coerce_values(args.params or [])
        rowcount, sql, sql_params = safe_update(
            args.table,
            data,
            where=args.where,
            params=params,
            dry_run=args.dry_run
        )
        print("SQL:", sql)
        print("Params:", sql_params)
        print("Affected rows:", rowcount)

    elif args.cmd == "update-raw":
        params = _coerce_values(args.params or [])
        rowcount, sql, sql_params = raw_update(
            args.table,
            set_clause=args.set_clause,
            where=args.where,
            params=params,
            dry_run=args.dry_run
        )
        print("SQL:", sql)
        print("Params:", sql_params)
        print("Affected rows:", rowcount)

if __name__ == "__main__":
    main()
