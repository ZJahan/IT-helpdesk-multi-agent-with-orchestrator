"""Rebuild the sample SQLite database with synthetic demo data."""
from database import get_connection, DB_PATH

ARTICLES = [
    ("network", "Reconnect to office Wi-Fi", "wifi,wi-fi,wireless,network,connection",
     "1. Turn Wi-Fi off and on. 2. Forget the office network and reconnect. 3. Restart the laptop. If the issue continues, contact the network team."),
    ("network", "Basic internet troubleshooting", "internet,browser,web,network",
     "Check whether other websites work. Restart the router only if you are responsible for it. If multiple colleagues are affected, report a possible network outage."),
    ("hardware", "Improve a slow laptop", "laptop,slow,performance,freezing,battery",
     "Restart the laptop, close unused applications, check available disk space, and install approved updates. If it remains slow, request a hardware health check."),
    ("software", "Application keeps crashing", "application,app,software,crash,error",
     "Close and reopen the application. Restart the computer and check for approved updates. Record the exact error message if the problem continues."),
    ("access", "Reset a forgotten password", "password,forgot,locked,login,account",
     "Use the organisation's approved password-reset portal. Never share your password. Contact the service desk if multi-factor authentication also fails."),
    ("email", "Troubleshoot email synchronisation", "email,outlook,mail,mailbox,sync",
     "Check internet connectivity, restart the email application, and verify that the mailbox is not full. If webmail works but the desktop app does not, contact IT support."),
    ("software", "Request approved software installation", "install,software,application,permission",
     "Submit a software installation request with the application name and business justification. Installation may require manager approval."),
]

SAMPLE_TICKETS = [
    ("My laptop is very slow when I open several applications.", "hardware", "Low"),
    ("I cannot connect to the office Wi-Fi.", "network", "Medium"),
    ("I forgot my password and cannot log in.", "access", "High"),
    ("Outlook is not synchronising my emails.", "email", "Low"),
    ("The application crashes whenever I open it.", "software", "Low"),
    ("The entire department has lost network access and business is stopped.", "network", "Critical"),
    ("I need permission to install a data analysis application.", "software", "Low"),
    ("My laptop battery drains very quickly.", "hardware", "Low"),
]

def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()
    cur = conn.cursor()
    cur.executescript("""
        DROP TABLE IF EXISTS tickets;
        DROP TABLE IF EXISTS knowledge_base;
        CREATE TABLE knowledge_base (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            title TEXT NOT NULL,
            keywords TEXT NOT NULL,
            solution TEXT NOT NULL
        );
        CREATE TABLE tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            category TEXT,
            priority TEXT,
            solution_title TEXT,
            escalated INTEGER,
            final_status TEXT
        );
    """)
    cur.executemany(
        "INSERT INTO knowledge_base (category, title, keywords, solution) VALUES (?, ?, ?, ?)",
        ARTICLES
    )
    # Synthetic examples are included for testing and browsing.
    cur.executemany(
        """INSERT INTO tickets
        (description, category, priority, solution_title, escalated, final_status)
        VALUES (?, ?, ?, ?, ?, ?)""",
        [(d, c, p, "Sample ticket - run assistant to generate a recommendation",
          int(p == "Critical"), "Sample") for d, c, p in SAMPLE_TICKETS]
    )
    conn.commit()
    conn.close()
    print(f"Created sample database: {DB_PATH}")
    print(f"Knowledge articles: {len(ARTICLES)} | Sample tickets: {len(SAMPLE_TICKETS)}")

if __name__ == "__main__":
    main()
