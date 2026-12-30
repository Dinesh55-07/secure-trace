import sqlite3


DATABASE_PATH = "securetrace.db"


def migrate(database_path=DATABASE_PATH):
    with sqlite3.connect(database_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                occurred_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                actor TEXT,
                action TEXT NOT NULL,
                resource_type TEXT,
                resource_id TEXT,
                result TEXT,
                details TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS detection_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                occurred_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                actor TEXT,
                detection_type TEXT NOT NOT NULL,
                suspect_filename TEXT,
                suspect_sha256 TEXT,
                matched_employee TEXT,
                confidence TEXT,
                decision_margin INTEGER,
                result TEXT,
                evidence TEXT
            )
        """)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_audit_action ON audit_logs(action)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_detection_type ON detection_attempts(detection_type)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_source_employee ON source_watermark_logs(employee_email)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_pdf_employee ON watermark_logs(employee_email)")


if __name__ == "__main__":
    migrate()
