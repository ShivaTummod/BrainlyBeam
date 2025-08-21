import os
from mysql.connector import connect, Error
from dotenv import load_dotenv

def get_connection():
    # Load environment variables from .env, if present
    load_dotenv()
    host = os.getenv("DB_HOST", "localhost")
    port = int(os.getenv("DB_PORT", "3306"))
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    database = os.getenv("DB_NAME")

    if not all([user, password, database]):
        raise RuntimeError("Missing DB_USER, DB_PASSWORD, or DB_NAME in environment (.env).")

    try:
        conn = connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            autocommit=False,  # we manage transactions manually
        )
        return conn
    except Error as e:
        raise RuntimeError(f"Failed to connect to MySQL: {e}")
