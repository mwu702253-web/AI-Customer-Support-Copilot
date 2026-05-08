import sqlite3
from pathlib import Path
from datetime import datetime

class TicketStore:
    def __init__(self, db_path="data/support_copilot.db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.init()

    def conn(self):
        return sqlite3.connect(self.db_path)

    def init(self):
        with self.conn() as c:
            c.execute("""
            CREATE TABLE IF NOT EXISTS tickets(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT,
                query TEXT,
                intent TEXT,
                sentiment TEXT,
                priority TEXT,
                evidence_ids TEXT,
                response TEXT
            )
            """)

    def insert(self, query, intent, sentiment, priority, evidence_ids, response):
        with self.conn() as c:
            c.execute(
                "INSERT INTO tickets(created_at,query,intent,sentiment,priority,evidence_ids,response) VALUES(?,?,?,?,?,?,?)",
                (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    query,
                    intent,
                    sentiment,
                    priority,
                    ",".join(evidence_ids),
                    response,
                ),
            )

    def recent(self, limit=20):
        with self.conn() as c:
            c.row_factory = sqlite3.Row
            rows = c.execute(
                "SELECT created_at,query,intent,sentiment,priority,evidence_ids,response FROM tickets ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]
