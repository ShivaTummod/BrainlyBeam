# MySQL Update Demo (Python + Raw SQL)

A minimal, production-style Python project that updates rows in a MySQL table using **parameterized SQL**.
Includes a CLI with safe and raw modes, transactions, and rollback on error.

## 1) Prerequisites
- Python 3.9+
- MySQL server running and reachable
- A database you can connect to (e.g. `testdb`)

## 2) Setup
```bash
# in the project folder
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt

# copy env template and edit with your credentials
cp .env.example .env
# then edit .env (DB_HOST, DB_USER, DB_PASSWORD, DB_NAME)
```

## 3) Create sample table + data (optional)
```bash
# initialize the demo table and seed data
python cli.py init-db
```

This runs `sample.sql` which creates a `users` table and inserts a few rows.

## 4) Update data (safe mode)
Use structured `key=value` pairs so we can generate parameterized SQL automatically.
```bash
# Update name and age where id = 1
python cli.py update users --data "name=Rahul,age=29" --where "id=%s" --params 1
```

- `--data` is a comma-separated list of `column=value` pairs.
- `--where` lets you use `%s` placeholders.
- `--params` are the values that fill the placeholders (space-separated).

Dry run (see the SQL & params without executing):
```bash
python cli.py update users --data "age=30" --where "name=%s" --params Rahul --dry-run
```

## 5) Update data (raw mode)
If you already have a `SET` clause string, pass it directly (still with `%s` placeholders!).
```bash
python cli.py update-raw users --set "email=%s" --where "id=%s" --params rahul@example.com 2
```

## 6) Notes
- All updates run inside a **transaction**. On error, changes are **rolled back**.
- We do minimal validation on table names. Keep them simple (letters, numbers, underscores).
- Always prefer **safe mode** to avoid SQL injection.
- `--dry-run` is your friend to verify the SQL and parameters before the update.

## 7) Files
- `cli.py` — command-line interface
- `updater.py` — update routines (safe & raw), transactions
- `db.py` — MySQL connection management via `.env`
- `sample.sql` — creates `users` table + seed data
- `.env.example` — copy to `.env` and edit
- `requirements.txt` — dependencies

## 8) Troubleshooting
- `Access denied`: check `DB_USER`, `DB_PASSWORD`.
- `Unknown database`: create the DB in MySQL or change `DB_NAME` in `.env`.
- SSL / networking: ensure MySQL binds to the right host and your firewall allows connections.
