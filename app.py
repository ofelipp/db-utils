import os
import re
import logging

from dependency_injection import database_service

logging.basicConfig(
    level=logging.DEBUG,
    format='[ %(asctime)s ] %(name)s | [%(levelname)s] %(message)s'
)

def read_sql_script(path: str) -> str:
    with open(path, 'r') as file:
        lines = file.readlines()

    script = "".join(lines)\
        .replace("\n", "")\
        .replace("    ", "")
    
    return script

def read_sql_data_script(path: str) -> str:
    with open(path, 'r') as file:
        lines = file.readlines()
    
    data = [eval(line) for line in lines]
    return data

def parse_table_name(sql_text):
    # Remove any newlines and extra spaces for easier parsing
    cleaned_sql = re.sub(r'\s+', ' ', sql_text).strip()

    # Match table name
    table_match = re.search(r'CREATE TABLE IF NOT EXISTS\s+(\w+)\s*\(', cleaned_sql, re.IGNORECASE)
    if not table_match:
        raise ValueError("Could not find a valid CREATE TABLE statement.")
    
    table_name = table_match.group(1)

    return table_name

def parse_table_columns(sql_text):
    # Match everything inside the parentheses
    columns_section_match = re.search(r'\((.*)\)', sql_text)
    if not columns_section_match:
        raise ValueError("Could not extract column definitions.")

    columns_section = columns_section_match.group(1)

    # Split by commas not within parentheses
    column_lines = re.split(r',(?![^\(]*\))', columns_section)

    # Parse each column definition
    columns = [
        (line.split(maxsplit=1)[0], line.split(maxsplit=1)[1]) 
        for line in column_lines
    ]
    return columns


def main():

    try:
        table_query = read_sql_script(os.getenv("TABLE_QUERY"))
        logging.info(f"table_query: {table_query}")

        insert_rows = read_sql_data_script(os.getenv("DATA_TABLE_QUERY"))

        table_name = parse_table_name(table_query)
        logging.info(f"table_name: {table_name}")

        table_columns = parse_table_columns(table_query)
        logging.info(f"table_columns: {table_columns}")

    except Exception as e:
        logging.error(
            """Cannot read/parse SQL files to create table. 
            Please validate the scripts."""
        )

    try:
        tables = database_service.list_tables()
        logging.info(f"Table list: {tables}")
    
    except Exception as e:
        logging.error(
            """Cannot retrieve information about tables.
            Please check the connection."""
        )
        raise e

    try:
        if table_name not in tables:
            logging.info(f"Creating table {table_name}..")
            database_service.create_table(table_name, table_columns)

        database_service.create_rows(table=table_name, rows=insert_rows)

    except Exception as e:
        logging.error(
            """Cannot create and/or populate the table. 
            Please check the connection and validate the scripts."""
        )
        raise e

    try:
        rows = []
        for i in range(10):
            row = database_service.read_row('sales', ('sale_id', i))
            logging.info(f"Row: {row}")
            rows.append(row)
    except Exception as e:
        logging.error(
            """Cannot read the table content.
            Please check the connection and the arguments passed."""
        )
        raise e

    database_service.disconnect()


if __name__ == "__main__":    
    main()
