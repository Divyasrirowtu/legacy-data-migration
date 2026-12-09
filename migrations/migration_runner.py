
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)


def run_migration():
    engine = create_engine(DATABASE_URL)

    migration_file = BASE_DIR / "migration_v2.sql"
    sql_script = migration_file.read_text(encoding="utf-8")

    try:
        with engine.begin() as connection:
            connection.exec_driver_sql(sql_script)

        print("Migration V2 tracking setup completed!")

    finally:
        engine.dispose()


if __name__ == "__main__":
    run_migration()
