"""Joiner object, has the joiner_function that joins all tasks.
Ready for phase 3"""

import log
import jjson
from joiner import with_scopus, with_unsri_db, with_crossref, with_citescore, with_afaca, with_doaj, with_j_id, with_jki
from functools import partial

def joiner_function_one(dic: dict, doi_unsri):
    scopus_filled = with_scopus.fill(dic)
    unsri_filled = with_unsri_db.fill(scopus_filled, doi_unsri) # Fills unfinished authors, affils, correspondants
    return unsri_filled
    
def joiner_function_two(dic: dict, doi_unsri):
    afaca_filled = with_afaca.fill(dic) # Fills authors, first author, corresponding author
    doaj_filled = with_doaj.fill(afaca_filled) # Fills doaj
    j_id_filled = with_j_id.fill(doaj_filled) # Fills j_id
    jki_filled = with_jki.fill(j_id_filled) # Fills categories
    return jki_filled
    
class Joiner:
    def __init__(self):
        log.INFO('--Starting joiner one--')
        cleaned_raw_scopus = jjson.read_from_JSON('temps/cleaned_raw_scopus.json')
        doi_unsri_scopus_db = jjson.read_from_JSON('temps/doi_unsri_scopus_db.json')
        
        log.INFO(f'Executing {len(cleaned_raw_scopus)} threads')
        log.DEBUG(f'Executing {len(cleaned_raw_scopus)} threads of joiner/joiner_function')
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor() as executor:
            ## partial function was an idea because I don't want the joiner_function opening every single time,
            ## so i passed the json instead hoping that it'll make it faster.
            fixed_list = list(executor.map(partial(joiner_function_one, doi_unsri = doi_unsri_scopus_db), 
                                           cleaned_raw_scopus))
            jjson.list_to_JSON(fixed_list, 'temps/temp_completed_result')
        
        
        # had to do this because threading for url request is kind of iffy.
        linear_dict_list = jjson.read_from_JSON('temps/temp_completed_result.json')
        processed_dict_list = []
        
        log.DEBUG(f'--Linear part--')
        linear_part_len = len(linear_dict_list)
        for i, one_dict in enumerate(linear_dict_list):
            log.DEBUG(f'Linear part: {i+1}/{linear_part_len}: ')
            crossref_filled = with_crossref.fill(one_dict) # Fills publishers and issn/eissn
            citescore_filled = with_citescore.fill(crossref_filled) # Fills citescores and publishers
            processed_dict_list.append(citescore_filled)
        
        log.INFO('--Starting joiner two--')
        with ThreadPoolExecutor() as executor:
            fixed_list = list(executor.map(partial(joiner_function_two, doi_unsri = doi_unsri_scopus_db), 
                                           processed_dict_list))
            jjson.list_to_JSON(fixed_list, 'temps/completed_result')