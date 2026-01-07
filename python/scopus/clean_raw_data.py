"""Clean data for use, """

import log
import jjson
import time

fields = ['subtypeDescription', 
                'title',
                'creator',
                'source_id',
                'doi',
                'eid', 
                'issn',
                'eIssn', 
                'publicationName', 
                'coverDate']

def remove_non_fields():
    """Takes in JSON file and keeps data based on selected fields (in module)"""
    
    log.DEBUG("Removing fields")
    fixed_list = []
    raw_scopus = jjson.read_from_JSON('temps/raw_scopus.json')
    t1 = time.time()

    for i_raw_scopus in raw_scopus:
        fixed_list.append({field: i_raw_scopus.get(field) for field in fields})

    """
    OPTION if want to use threads, works fully.
    from concurrent.futures import ThreadPoolExecutor
    def process_entry(i_raw_scopus):
        return {field: i_raw_scopus.get(field) for field in fields}
    
    with ThreadPoolExecutor() as executor:
        fixed_list = list(executor.map(process_entry, raw_scopus))
    """
    
    jjson.list_to_JSON(fixed_list, "temps/cleaned_raw_scopus")
    log.DEBUG(f'Spent {time.time() - t1} removing fields')