"""Main file for all that is scopus."""


from scopus.get_author_works import search
from scopus.clean_raw_data import remove_non_fields
import log
import jjson
class Scopus:
    """This object runs all Scopus data cleaning and researching."""
    def __init__(self, AUID: str):
        self.AUID = AUID
        log.DEBUG(f'{AUID} set to Scopus object')
        
        log.DEBUG('Using scopus.get_author_works search to write a json')
        search(self.AUID)
        
        log.DEBUG('Using scopus.clean_raw_data remove_non_fields to write a json') 
        remove_non_fields()

