"""Functions for creating ki_kid entries,
* based on this https://www.w3schools.com/python/python_mysql_insert.asp"""
import datetime
from submit.msql_get import Connector
from global_variables import global_var
import log

def available_id_ki():
    query = "SELECT `id_karya_ilmiah` FROM `karya_ilmiah`;"

    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query)
    query_result = cursor.fetchall()
    cursor.close()
    conn.close()

    id_list = [''.join(i) for i in query_result]
    id_list = [int(i) for i in id_list]
    
    return (max(id_list)) + 1

def available_id_kid():
    query = "SELECT `id_karya_ilmiah_dosen` FROM `karya_ilmiah_dosen`;"

    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query)
    query_result = cursor.fetchall()
    cursor.close()
    conn.close()

    id_list = [(i[0]) for i in query_result] ### 😡 Why the hell is this id not varchar like the other one,
    # it's 5 in the morning and I would like to get some sleep 💤
    
    return (max(id_list)) + 1

def create(dict: dict):
    
    query = """
        INSERT INTO `karya_ilmiah`
            (id_karya_ilmiah, jenis_karya_ilmiah, title, nama_jurnal, authors,
            j_id, sourceid, cover_date, doi, scopus_eid, publisher, issn,
            percentile_terbit, citeScore_terbit, is_doaj_indexed, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
    """
    
    percentile_terbit = dict.get('percentile_terbit')
    if not percentile_terbit: percentile_terbit = -1
    citeScore_terbit = dict.get('citeScore_terbit')
    if not citeScore_terbit: citeScore_terbit = -1
    
    id_karya_ilmiah = available_id_ki()
    created_at = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    values = (
        id_karya_ilmiah,
        dict.get('jenis_karya_ilmiah'),
        dict.get('title'),
        dict.get('nama_jurnal'),
        dict.get('authors'),
        dict.get('j_id'),
        dict.get('sourceid'),
        dict.get('cover_date'),
        dict.get('doi'),
        dict.get('scopus_eid'),
        dict.get('publisher'),
        dict.get('issn'),
        percentile_terbit,
        citeScore_terbit,
        dict.get('is_doaj_indexed'),
        created_at,
    )   
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
        
    if 'afaca' in dict.get('signature'):
        is_fa = dict.get('is_fa')
        is_fa_unsri = dict.get('is_fa_unsri')
        is_ca = dict.get('is_ca')
        is_ca_unsri = dict.get('is_ca_unsri')
    else:
        is_fa, is_fa_unsri, is_ca, is_ca_unsri = 0, 0, 0, 0
    
    query = """
        INSERT INTO `karya_ilmiah_dosen`
        (id_karya_ilmiah_dosen, id_dosen, id_karya_ilmiah, 
        is_fa, is_fa_unsri, is_ca, is_ca_unsri, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
    """
    created_at = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    values = (
        available_id_kid(),
        global_var.id_dosen,
        id_karya_ilmiah,
        is_fa,
        is_fa_unsri,
        is_ca,
        is_ca_unsri,
        created_at,
    )
    log.DEBUG(f"Creating id_karya_ilmiah {id_karya_ilmiah} entry to karya_ilmiah and karya_ilmiah_dosen")
    log.INFO(f"Creating id_karya_ilmiah {id_karya_ilmiah} entry to karya_ilmiah and karya_ilmiah_dosen")
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()