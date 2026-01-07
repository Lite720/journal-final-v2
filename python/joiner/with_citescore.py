"""Calls citescore.py and combines result with previous_dict,
* 'publisher'
* 'citeScore_terbit'
* 'percentile_terbit'
* 'citeScore_current'
* 'percentile_current'
"""

import log
from joiner import citescore
import time
def fill(previously_filled):
    "This fills authors based on issn, coverdate, and eissn"
    cover_date = previously_filled.get('cover_date')
    issn = previously_filled.get('issn')
    eissn = previously_filled.get('eissn')
    
    for retries in range(3):
        try:
            citescore_dict = citescore.by_issn(issn, cover_date, eissn)
            break
        except Exception as e:
            duration = 2
            time.sleep(duration)
            log.DEBUG(f'citescore exception {e}, issn {issn} {eissn}, trying again in {duration} seconds')        
    
    try:
        citescore_dict
    except Exception as e:
        return previously_filled
    
    if (not citescore_dict) or (citescore_dict == None):
        return previously_filled
    
    previously_filled['signature'].append('citescore')
    previously_filled['percentile_terbit'] = citescore_dict.get('percentile_terbit')
    previously_filled['citeScore_terbit'] = citescore_dict.get('citeScore_terbit')
    previously_filled['current_percentile'] = citescore_dict.get('percentile_current')
    previously_filled['current_citescore'] = citescore_dict.get('citeScore_current')
    previously_filled['publisher'] = citescore_dict.get('publisher')
    
    return previously_filled