import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DB_URL = os.getenv("POSTGRES_DB_URL")

def get_db_engine():
    if not DB_URL:
        raise ValueError("POSTGRES_DB_URL is not set in .env")
    return create_engine(DB_URL)

def execute_query(query, params=None):
    """Executes INSERT/UPDATE/DELETE queries."""
    engine = get_db_engine()
    with engine.connect() as conn:
        result = conn.execute(text(query), params or {})
        conn.commit()
        return result

def fetch_dataframe(query, params=None):
    """Fetches SELECT queries directly into Pandas."""
    engine = get_db_engine()
    return pd.read_sql(query, engine, params=params)