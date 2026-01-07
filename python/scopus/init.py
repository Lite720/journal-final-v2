"""Wrapper for Pyblio module, primary use is for init of said module."""

from scopus.key_rand import selector
import log
import pybliometrics
from pybliometrics.scopus import ScopusSearch

log.INFO("Starting scopus module init.")
log.DEBUG("Checking if Pyblio key is right or not.")

while True:
    try:
        keykey = selector.key_selected
        pybliometrics.scopus.init(keys=[keykey,''])
        log.DEBUG(f"Pyblio's config file {pybliometrics.scopus.utils.constants.CONFIG_FILE}")
        log.DEBUG(f"Init with {keykey}")
        
        log.DEBUG("Testing AU-ID 56582818700 Search.")
        test_search = ScopusSearch('AU-ID(56582818700)', download=False, subscriber=False)
        log.INFO(f"Pyblio key works with {keykey}")
        log.DEBUG(f"Pyblio key works with {keykey} returns {test_search.get_results_size()} amount.")
        if test_search.get_results_size() < 50:
            log.WARNING("Result size not as expected.")
            log.DEBUG("Result size should be more than 50, consult with author 56582818700")
        break
    
    except Exception as e:
        log.WARNING("Problem with key, retrying with other Pyblio key.")
        log.DEBUG("Problem with key, retrying with other Pyblio key.")
        log.DEBUG(e)
        keykey = selector.retry
        ...
