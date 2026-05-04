# Create MySQL database
import pymysql
from dotenv import load_dotenv
import os

load_dotenv("xiaoan.env")

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "smart_medbox")

try:
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD
    )
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    cursor.execute("SHOW DATABASES")
    print(f"[OK] Database '{DB_NAME}' created or already exists")
    print("\nDatabases:", [d[0] for d in cursor.fetchall()])
    conn.close()
except Exception as e:
    print(f"[ERROR] {e}")