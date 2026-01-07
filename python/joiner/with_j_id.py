"""Finds j_id field to fill base dict."""


import jjson
def fill(previous_dict):
    eissn = previous_dict.get('eissn')
    if not eissn:
        return previous_dict
    
    raw_j_id_dict = jjson.read_from_JSON('temps/e_issn_jid_db.json')
    
    found_j_id_dict = raw_j_id_dict[0].get(eissn)

    if not found_j_id_dict:
        return previous_dict
    
    previous_dict['signature'].append('j_id')
    j_id = found_j_id_dict.get('jid')
    if j_id: previous_dict['j_id'] = j_id 
    return previous_dict