"""Function to create jurnal_scopus entries
* based on this https://www.w3schools.com/python/python_mysql_insert.asp"""

import datetime
from submit.msql_get import Connector
import log
def create(dict: dict):

    current_percentile = dict.get('current_percentile')
    if not current_percentile: current_percentile = -1
    current_citescore = dict.get('current_citescore')
    if not current_citescore: current_citescore = -1

    query = """
            INSERT INTO `jurnal_scopus`
            (sourceid, source_name, issn, publisher,
            current_percentile, current_citescore, updated_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
    
    log.DEBUG(f"Creating sourceid {dict.get('sourceid')} entry to jurnal_scopus")
    log.INFO(f"Creating sourceid {dict.get('sourceid')} entry to jurnal_scopus")
    
    updated_at = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    values = (
        dict.get('sourceid'),
        dict.get('nama_jurnal'),
        dict.get('issn'),
        dict.get('publisher'),
        current_percentile,
        current_citescore,
        updated_at,
    )
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()