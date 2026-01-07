"""Finds appropriate fields to fill previously_filled
* authors <- Author full names (necessary for full identification)
* authors_affils <- Authors with affiliations (for is_unsri)
* correspondance <- Correspondence Address (for is ca)
"""
import log
def fill(previously_filled, doi_unsri):
    "This fills authors based on Doi"
    curr_doi = previously_filled.get('doi')
    if curr_doi == None:
        return previously_filled
    
    try:
        curr_doi_dict = doi_unsri[0][curr_doi.lower()]
        previously_filled['authors'] = curr_doi_dict.get('Author full names')
        previously_filled['authors_affils'] = curr_doi_dict.get('Authors with affiliations')
        previously_filled['correspondance'] = curr_doi_dict.get('Correspondence Address')
        
        previously_filled['signature'].append('unsri_db')
        return previously_filled
    except Exception as e:
        log.DEBUG(f'Doi in this thread not found: {curr_doi.lower()}')
        return previously_filled