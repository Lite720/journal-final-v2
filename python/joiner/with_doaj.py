"""Calls doaj.py and combines results with previous_dict"""


from joiner import doaj
import log
import time
def fill(previous_dict):
    """Adds is_doaj_indexed to previous_dict"""
    
    doaj_indexed = doaj.by_issn(previous_dict)
    
    if doaj_indexed == 'retry':
        for retries in range(3):
            doaj_indexed = doaj.by_issn(previous_dict)
            if doaj_indexed != 'retry':
                break
            time.sleep(2)
    
    if doaj_indexed == 'retry':
        log.DEBUG(f'After 3 retries, doaj with issn {previous_dict.get("issn")} did not return 200')
        doaj_indexed = False    
        
    previous_dict['signature'].append('doaj')
    previous_dict['is_doaj_indexed'] = doaj_indexed
        
    return previous_dict