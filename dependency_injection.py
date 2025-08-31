import os
from dotenv import load_dotenv

from src.port.outbound.database import IDatabase
from src.adapter.database_sqlite import DatabaseSQLite

def get_database_service(type: str) -> IDatabase:
    if type == "SQLite":
        return DatabaseSQLite(database="sql/sales.db")
    else:
        raise NotImplementedError()


load_dotenv(".env")

database_service = get_database_service(type=os.getenv("DATABASE_TYPE"))


if __name__ == "__main__":
    print("Running dependency injection like main..")