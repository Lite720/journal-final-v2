import datetime
import log
import jjson

from submit.msql_get import Connector
from submit.conditions import is_doi_found, is_sourceid_found
from submit.update import ki_kid as update_ki_kid 
from submit.update import scopus as update_scopus
from submit.create import ki_kid as create_ki_kid
from submit.create import scopus as create_scopus


class Submit():
    def __init__(self):
        log.INFO('Submit object created')
        log.DEBUG('Submit object created')
        self.submit_list_dict = jjson.read_from_JSON('temps/completed_result.json')
        log.DEBUG(f'Check if type is dict -> {type(self.submit_list_dict[0])}')
        Submit.per_dict(self)
    
    def decide(curr_dict: dict):
        """Returns `-1` if does not have doi and shouldn't run, 
        else returns two booleans."""
        doi = curr_dict.get('doi')
        if not doi:
            return None, None
        
        sourceid = curr_dict.get('sourceid')
            
        is_doi = is_doi_found(doi)       
        is_sourceid = is_sourceid_found(sourceid)

        return is_doi, is_sourceid
    
    def per_dict(self):
        """Runs depending on is_doi and is_sourceid."""
        
        none_count = 0
        
        for i, dict in enumerate(self.submit_list_dict):
            to_update_ki_kid, to_update_scopus = Submit.decide(dict)
            log.DEBUG(f">>>> Decided work {i}: (update ki/kid {(to_update_ki_kid)}), (update scopus {to_update_scopus})")

            if to_update_scopus == True:
                log.DEBUG(f'>> Work {i}: Updating jurnal_scopus entry.')
                update_scopus.update(dict)
            
            if to_update_ki_kid == True:
                log.DEBUG(f'>> Work {i}: Updating karya_ilmiah and karya_ilmiah_dosen entry.')
                update_ki_kid.update(dict) ### ambigous, if kid doesn't exist it creates, otherwise update.
            
            if to_update_scopus == False:
                log.DEBUG(f'>> Work {i}: Creating jurnal_scopus entry.')
                create_scopus.create(dict)
            
            if to_update_ki_kid == False:
                log.DEBUG(f'>> Work {i}: Creating karya_ilmiah and karya_ilmiah_dosen entry.')
                create_ki_kid.create(dict)
        
        log.INFO(f"{len(self.submit_list_dict) - none_count}/{len(self.submit_list_dict)} works submitted!")
        log.DEBUG(f"Not submitted count {none_count}")
        log.DEBUG(f"Submitted count {len(self.submit_list_dict) - none_count}/{len(self.submit_list_dict)}")