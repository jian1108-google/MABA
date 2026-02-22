"""Check what columns exist in contractors table"""

import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

db_path = os.getenv("DATABASE_URL", "sqlite:///./maba.db").replace("sqlite:///", "")

if not os.path.exists(db_path):
    print(f"❌ Database file not found: {db_path}")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("📊 Current contractors table structure:")
cursor.execute("PRAGMA table_info(contractors)")
columns = cursor.fetchall()

for col in columns:
    print(f"  - {col[1]} ({col[2]})")

print(f"\n📝 Total columns: {len(columns)}")

conn.close()

