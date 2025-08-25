import random, string
from typing import Optional
from database import get_connection, now_iso

ALPHABET = string.ascii_letters + string.digits

def generate_id(length: int = 6) -> str:
    return ''.join(random.choices(ALPHABET, k=length))

def create_short_link(target_url: str, base_url: str) -> tuple[str, str]:
    short_id = generate_id()
    conn = get_connection()
    with conn:
        conn.execute(
            "INSERT INTO links (id, target_url, clicks, created_at) VALUES (?,?,0,?)",
            (short_id, target_url, now_iso()),
        )
    conn.close()
    return short_id, f"{base_url.rstrip('/')}/{short_id}"

def get_link(short_id: str) -> Optional[dict]:
    conn = get_connection()
    row = conn.execute("SELECT * FROM links WHERE id=?", (short_id,)).fetchone()
    conn.close()
    return dict(row) if row else None

def register_click(short_id: str) -> None:
    from database import now_iso
    conn = get_connection()
    with conn:
        conn.execute(
            "UPDATE links SET clicks = clicks + 1, last_click_at=? WHERE id=?",
            (now_iso(), short_id),
        )
    conn.close()
