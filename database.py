import os
import sqlite3
from pathlib import Path
from datetime import datetime

# Check if running in production (Vercel/Supabase)
DATABASE_URL = os.getenv("DATABASE_URL")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if DATABASE_URL or SUPABASE_URL:
    # Production: Use PostgreSQL
    import psycopg2
    from psycopg2.extras import RealDictCursor
    
    def get_connection():
        if SUPABASE_URL:
            # Supabase connection
            conn_string = f"postgresql://postgres:[password]@{SUPABASE_URL.replace('https://', '').replace('http://', '')}:5432/postgres"
            conn = psycopg2.connect(DATABASE_URL or conn_string, cursor_factory=RealDictCursor)
        else:
            conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
        return conn
    
    SCHEMA_SQL = """
    CREATE TABLE IF NOT EXISTS links (
        id TEXT PRIMARY KEY,
        target_url TEXT NOT NULL,
        clicks INTEGER NOT NULL DEFAULT 0,
        created_at TEXT NOT NULL,
        last_click_at TEXT
    );
    CREATE INDEX IF NOT EXISTS idx_links_created_at ON links(created_at);
    """
else:
    # Development: Use SQLite
    DB_PATH = Path(__file__).resolve().parent / "database.db"
    
    def get_connection():
        conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn
    
    SCHEMA_SQL = """
    CREATE TABLE IF NOT EXISTS links (
        id TEXT PRIMARY KEY,
        target_url TEXT NOT NULL,
        clicks INTEGER NOT NULL DEFAULT 0,
        created_at TEXT NOT NULL,
        last_click_at TEXT
    );
    CREATE INDEX IF NOT EXISTS idx_links_created_at ON links(created_at);
    """

def init_db():
    conn = get_connection()
    with conn:
        if DATABASE_URL or SUPABASE_URL:
            # PostgreSQL
            cursor = conn.cursor()
            cursor.execute(SCHEMA_SQL)
            conn.commit()
        else:
            # SQLite
            conn.executescript(SCHEMA_SQL)
    conn.close()

def now_iso() -> str:
    return datetime.utcnow().isoformat()
