"""Functions for searching using ScopusSearch"""


import log
import jjson
from pybliometrics.scopus import ScopusSearch

def search(authorID: str):
    """Search using scopus search AND writes a json"""
    try:
        query = ScopusSearch(f'AU-ID({authorID})', download=True, subscriber=False)
        log.DEBUG(f'ScopusSearch succeded {query.get_results_size()} data found')
        jjson.scopus_to_JSON(query, 'temps/raw_scopus')
    except Exception as e:
        log.DEBUG(f'ScopusSearch or query was not found. -> {e}')
        log.WARNING('ScopusSearch or query was not found.')