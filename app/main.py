import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

def main():
    print("Starting Legacy Data Migration Project")

    database_url = (
        f"postgresql+psycopg2://"
        f"{os.getenv('DB_USER')}:"
        f"{os.getenv('DB_PASSWORD')}@"
        f"{os.getenv('DB_HOST')}:"
        f"{os.getenv('DB_PORT')}/"
        f"{os.getenv('DB_NAME')}"
    )

    engine = create_engine(database_url)

    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version()"))

            print("Database connection successful!")
            print(result.scalar())

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
