import os, urllib.parse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

def _build_url_from_parts():
    host = os.getenv("DB_SERVER", "mssql")
    port = os.getenv("DB_PORT", "1433")
    db   = os.getenv("DB_NAME", "farmdb")
    user = os.getenv("DB_USER", "sa")
    pwd  = os.getenv("DB_PASSWORD", "YourStrong!Passw0rd")
    driver = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
    params = urllib.parse.quote_plus(
        f"DRIVER={{{driver}}};SERVER={host},{port};DATABASE={db};UID={user};PWD={pwd};"
        "TrustServerCertificate=Yes;Encrypt=Yes"
    )
    return f"mssql+pyodbc:///?odbc_connect={params}"

DATABASE_URL = os.getenv("DATABASE_URL") or _build_url_from_parts()

engine = create_engine(DATABASE_URL, future=True, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
