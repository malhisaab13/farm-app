import os
import pyodbc
from dotenv import load_dotenv

load_dotenv()

server = os.getenv("DB_SERVER", "localhost")
port   = os.getenv("DB_PORT", "1433")
db     = os.getenv("DB_NAME", "master")
user   = os.getenv("DB_USER", "sa")
pwd    = os.getenv("DB_PASSWORD")
driver = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")

conn_str = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server},{port};"
    f"DATABASE={db};"
    f"UID={user};PWD={pwd};"
    "TrustServerCertificate=Yes;"
    "Encrypt=Yes"
)

try:
    with pyodbc.connect(conn_str, timeout=5) as conn:
        cur = conn.cursor()
        cur.execute("SELECT DB_NAME() AS CurrentDB, @@VERSION AS Ver;")
        row = cur.fetchone()
        print("✅ Connected")
        print("Database:", row[0])
        print("Version:", row[1].splitlines()[0])
except Exception as e:
    print("❌ Connection failed:", e)
