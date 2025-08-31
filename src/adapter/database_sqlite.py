import logging
import re
import sqlite3
from typing import List, Tuple, Dict

from src.port.outbound.database import IDatabase

logger = logging.getLogger(__name__)


def create_sql_script(table: str, columns: List[Tuple[str, str]]) -> str:
    query_columns = []
    for column in columns:
        query_columns.append(" ".join(column))
    
    query_columns = ",".join(query_columns)
    query = f"""CREATE TABLE IF NOT EXISTS {table} ({query_columns});"""
    return query


class DatabaseSQLite(IDatabase):

    def __init__(self, database: str):
        super().__init__()
        self.__conn, self.__cursor = self.connect(database=database)

    def connect(self, database: str):
        try:
            conn = sqlite3.connect(database)
            cursor = conn.cursor()
        except Exception as e:
            raise e
        
        return conn, cursor
    
    def disconnect(self):
        self.__conn.close()
        del self.__conn, self.__cursor
    
    def create_table(self, table: str, columns: List[Tuple[str, str]]):
        logger.debug(f"Creating table '{table}'..")
        try:
            create_query = create_sql_script(table, columns)
            self.__cursor.execute(create_query)
            
            if table not in self.list_tables():
                raise KeyError("Table not created. Please validate your script.")

            self.__conn.commit()
            logger.info(f"Table {table} sucessfully created..")
        
        except Exception as e:
            raise KeyError("Table not created. Please check your script.", e)

    def create_row(self, table: str, row: Tuple[str]):
        query = f"""INSERT INTO {table} 
            (sale_date, customer_name, product, quantity, price) 
            VALUES (?, ?, ?, ?, ?)
        """
        self.__cursor.execute(query, row)
        self.__conn.commit()
        logger.debug(f"Row {row} in '{table}' table was sucessfully inserted..")

    def create_rows(self, table: str, rows: List[Tuple[str]]):
        query = f"""INSERT INTO {table} 
            (sale_date, customer_name, product, quantity, price) 
            VALUES (?, ?, ?, ?, ?)
        """
        try:
            self.__cursor.executemany(query, rows)
            self.__conn.commit()
        except sqlite3.OperationalError as e:
            raise Exception('Cannot insert all rows. Please check the sent content.', e)
        
        logger.debug(f"{len(rows)} rows are inserted in '{table}' table sucessfully..")

    def list_tables(self) -> List[str]:
        result = self.__cursor.execute("SELECT name FROM sqlite_master;")
        table_list = [table[0] for table in result.fetchall()]
        return table_list
    
    def read_row(self, table: str, primary_key: Tuple[str, str]) -> Tuple[str]:
        query = f"SELECT * FROM {table} WHERE {primary_key[0]} = {primary_key[1]};"
        result = self.__cursor.execute(query)

        if result is None:
            raise KeyError(
                f"There's no value {primary_key[1]} for column {primary_key[0]}"
            )

        row = result.fetchone()
        return row
