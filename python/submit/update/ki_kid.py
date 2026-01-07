"""Functions for updating ki_kid,
* based on this https://www.scaler.com/topics/update-multiple-columns-in-sql/"""
import datetime
from submit.msql_get import Connector
from global_variables import global_var
import log

def available_id_kid():
    query = "SELECT `id_karya_ilmiah_dosen` FROM `karya_ilmiah_dosen`;"

    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query)
    query_result = cursor.fetchall()
    cursor.close()
    conn.close()

    id_list = [(i[0]) for i in query_result]
    return (max(id_list)) + 1

def update(dict: dict):
    
    query = """
        UPDATE `karya_ilmiah`
        SET jenis_karya_ilmiah = %s,
            title = %s,
            nama_jurnal = %s,
            authors = %s,
            j_id = %s,
            sourceid = %s,
            cover_date = %s,
            scopus_eid = %s,
            publisher = %s,
            issn = %s,
            percentile_terbit = %s,
            citeScore_terbit = %s,
            is_doaj_indexed = %s,
            updated_at = %s
        WHERE doi = %s;
    """
    
    percentile_terbit = dict.get('percentile_terbit')
    if not percentile_terbit: percentile_terbit = -1
    citeScore_terbit = dict.get('citeScore_terbit')
    if not citeScore_terbit: citeScore_terbit = -1
    
    updated_at = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    values = (
        dict.get('jenis_karya_ilmiah'),
        dict.get('title'),
        dict.get('nama_jurnal'),
        dict.get('authors'),
        dict.get('j_id'),
        dict.get('sourceid'),
        dict.get('cover_date'),
        dict.get('scopus_eid'),
        dict.get('publisher'),
        dict.get('issn'),
        percentile_terbit,
        citeScore_terbit,
        dict.get('is_doaj_indexed'),
        updated_at,
        dict.get('doi')
    )   
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    
    
    #### ---- 🟦 Ambigious, searches if kid exist for this doi, if not, creats
    #### -------  otherwise just update.
    ### before we update, select the id_ki ⬇️
    query = """
        SELECT `id_karya_ilmiah`
        FROM karya_ilmiah
        WHERE doi = %s
    """
    
    values = (dict.get('doi'),)
    
    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query, values)
    id_karya_ilmiah = cursor.fetchall()[0][0] # this is id_ki necessary to search for the next step.
    
    to_be_created = False
    query = """
        SELECT `id_karya_ilmiah_dosen`
        FROM karya_ilmiah_dosen
        WHERE id_karya_ilmiah = %s
        AND id_dosen = %s
    """
    values = (id_karya_ilmiah, global_var.id_dosen)

    conn = Connector().conn
    cursor = conn.cursor()
    cursor.execute(query, values)
    temp_ = cursor.fetchall()
    if temp_ == []: # this basically means that id_kid doesn't exist and then we need to create one for this dosen
        to_be_created = True
    
    if 'afaca' in dict.get('signature'):
        is_fa = dict.get('is_fa')
        is_fa_unsri = dict.get('is_fa_unsri')
        is_ca = dict.get('is_ca')
        is_ca_unsri = dict.get('is_ca_unsri')
    else:
        is_fa, is_fa_unsri, is_ca, is_ca_unsri = 0, 0, 0, 0
    
    
    ### CREATE!!
    if to_be_created:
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
        log.DEBUG(f'>> Spesifically creating a dosen new kid_id {id_karya_ilmiah}')
        cursor.execute(query, values)
        conn.commit()
        
    ### JUST UPDATE
    else:
        query = """
            UPDATE `karya_ilmiah_dosen`
            SET is_fa = %s,
                is_fa_unsri = %s,
                is_ca = %s,
                is_ca_unsri = %s,
                updated_at = %s
            WHERE id_karya_ilmiah = %s
            AND id_dosen = %s;
        """
        updated_at = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        values = (
            is_fa,
            is_fa_unsri,
            is_ca,
            is_ca_unsri,
            updated_at,
            id_karya_ilmiah,
            global_var.id_dosen,
        )
        
        cursor.execute(query, values)
        conn.commit()
    # ------
    
    
    log.DEBUG(f"Updating fields based on doi {dict.get('doi')} for karya_ilmiah and karya_ilmiah_dosen")
    log.INFO(f"Updating fields based on doi {dict.get('doi')} for karya_ilmiah and karya_ilmiah_dosen")

    cursor.close()
    conn.close()