import sqlite3

from app.database import DATABASE_PATH

def seed_database() -> None:
    conn = sqlite3.connect(str(DATABASE_PATH))
    cursor = conn.cursor()

    cursor.execute("DELETE FROM transactions")
    cursor.execute("DELETE FROM users")

    with open("seed.sql", "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()

    print(f"Database seeded successfully at {DATABASE_PATH}!")