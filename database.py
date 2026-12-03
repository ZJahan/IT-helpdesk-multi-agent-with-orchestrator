"""SQLite access helpers."""
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).parent / "data" / "helpdesk.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def search_knowledge_base(category, ticket_text):
    """Return relevant articles using simple category and keyword matching."""
    text = ticket_text.lower()
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, category, title, keywords, solution FROM knowledge_base"
    ).fetchall()
    conn.close()

    ranked = []
    for row in rows:
        keywords = [w.strip().lower() for w in row["keywords"].split(",")]
        score = 3 if row["category"] == category else 0
        score += sum(1 for word in keywords if word and word in text)
        if score > 0:
            ranked.append((score, dict(row)))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return [item[1] for item in ranked if item[0] > 0]

def save_ticket(ticket_text, result):
    conn = get_connection()
    cur = conn.execute(
        """INSERT INTO tickets
        (description, category, priority, solution_title, escalated, final_status)
        VALUES (?, ?, ?, ?, ?, ?)""",
        (
            ticket_text,
            result["classification"]["category"],
            result["priority"]["priority"],
            result["resolution"]["solution_title"],
            int(result["quality"]["escalate"]),
            "Escalated" if result["quality"]["escalate"] else "Suggested solution"
        )
    )
    ticket_id = cur.lastrowid
    conn.commit()
    conn.close()
    return ticket_id
