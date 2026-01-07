"""Get columns from the database."""

import log
from submit.msql_get import Connector
def get_index_columns(table_name, field_name):
    """Get the index position of a column based on the field name.
    * table_name: the name of the table
    * field_name: the name of the field
    Example: `get_index_columns("table_name", "doi")`
    """
    
    query = f"""SELECT COLUMN_NAME
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_NAME = '{table_name}'"""
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query)
    query_result = cursor.fetchall()
    cursor.close()
    conn.close()
    
    found_i = None    
    
    for found_i, col in enumerate(query_result):
        if col[0] == field_name:
            return found_i

    if not found_i:
        log.DEBUG(f"Column {field_name} not found, check database if there is something different")