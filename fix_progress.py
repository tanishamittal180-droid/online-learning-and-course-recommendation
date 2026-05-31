from utils.db import conn

cursor = conn.cursor()

try:
    cursor.execute("""
    ALTER TABLE progress
    ADD COLUMN percentage INTEGER DEFAULT 0
    """)

    conn.commit()

    print("✅ percentage column added")

except Exception as e:
    print("Error:", e)