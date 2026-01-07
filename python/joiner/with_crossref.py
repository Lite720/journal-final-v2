"""Finds eissn, publisher.
* fetched by `requests` module."""

from crossref.restful import Works
import requests
import log
import time
def fill(previous_dict):

    for retry in range(4):
        try:
            url = "https://api.crossref.org/works/%s" %(previous_dict.get('doi'),)
            response = requests.get(url, timeout=15)
            break
        except requests.exceptions.Timeout:
            log.DEBUG('Crossref has timed out, retrying in 1 second!')
            time.sleep(1)

    try:
        data = response.json() # try this because if it can't json, then response failed, or doi false.
        data = data.get('message')
    except Exception as e:
        log.DEBUG('Crossref: response failed, or doi false..')
        return previous_dict

    publisher = data.get('publisher')
    issn = None
    eissn = None

    
    if not data.get('issn-type'):
        return previous_dict
    
    if len(data.get('issn-type')) > 1:
        if data.get('issn-type')[1].get('type') == "electronic":
            eissn = data.get('ISSN')[1]
            issn = data.get('ISSN')[0]
        else:    
            eissn = data.get('ISSN')[0]
            issn = data.get('ISSN')[1]
    else:
        if data.get('issn-type')[0].get('type') == "electronic":
            eissn = data.get('ISSN')
        else:
            issn = data.get('ISSN')
    
    if issn:
        if type(issn) == list:
            previous_dict['issn'] = issn[0].replace('-','')    
        else:
            previous_dict['issn'] = issn.replace('-','')
    if eissn:
        if type(eissn) == list:
            previous_dict['eissn'] = eissn[0].replace('-','')
        else:
            previous_dict['eissn'] = eissn.replace('-','')

    if publisher:
        if type(publisher) == list: publisher = publisher[0]
        previous_dict['publisher'] = publisher
    
    previous_dict['signature'].append('crossref')

    return previous_dict