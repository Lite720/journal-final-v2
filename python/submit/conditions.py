"""Returns the fate of each work, based on is_doi_found and is_sourceid_found."""

""" is_doi_found:
    yes -> is_sourceid_found:
        yes -> update scopus, update ki, update kid with known id
        no -> create scopus, update ki, update kid with known id
    no -> is_sourceid_found:
        yes -> create ki and kid with new id, update scopus
        no -> create scopus, create ki and kid with new id. 
"""

from submit.msql_get import Connector

def is_found(table_name, column_name, value_string: str):
    query = f"SELECT * FROM `{table_name}` WHERE `{column_name}` LIKE '{value_string.lower()}';"
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query)
    query_result = cursor.fetchall()
    cursor.close()
    conn.close()
    
    if query_result == []:
        return False
    else:
        return True

def is_doi_found(doi_string):
    return is_found("karya_ilmiah", "doi", doi_string)

def is_sourceid_found(sourceid_string):
    return  is_found("jurnal_scopus", "sourceid", sourceid_string)