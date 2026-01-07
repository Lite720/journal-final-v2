"""Function to update jurnal_scopus
* based on this https://www.scaler.com/topics/update-multiple-columns-in-sql/"""
import datetime
from submit.msql_get import Connector
import log
def update(dict: dict):
    current_percentile = dict.get('current_percentile')
    if not current_percentile: current_percentile = -1
    current_citescore = dict.get('current_citescore')
    if not current_citescore: current_citescore = -1


    query = """
            UPDATE `jurnal_scopus`
            SET source_name = %s,
                issn = %s,
                publisher = %s,
                current_percentile = %s,
                current_citescore = %s,
                created_at = %s
            WHERE sourceid = %s;
        """
        
    created_at = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    values = (
        dict.get('nama_jurnal'),
        dict.get('issn'),
        dict.get('publisher'),
        current_percentile,
        current_citescore,
        created_at,
        dict.get('sourceid')
    )
    
    log.DEBUG(f"Updating fields based on sourceid {dict.get('sourceid')} for karya_ilmiah and karya_ilmiah_dosen")
    log.INFO(f"Updating fields based on sourceid {dict.get('sourceid')} for karya_ilmiah and karya_ilmiah_dosen")
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    
    ...