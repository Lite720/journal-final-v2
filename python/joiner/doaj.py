"""Finds DOAJ indexed passed by issn.
* fetched by `requests` module."""

import requests

def by_issn(previous_dict):
    """issn is read through previous dict, no need to pass issn
        Returns:
        * False, not found
        * True, found
        * 'retry', status code didn't return 200"""
    
    issn = previous_dict.get('issn')
    if not issn:
        return False
    
    has_strip = False
    for char in issn:
        if char == '-':
            has_strip = True
            break
    if not has_strip:
        if len(issn) == 8:
            issn = issn[:4] + '-' + issn[4:]
    
    doaj_api = f"https://doaj.org/api/v4/search/journals/issn:{issn}"

    response = requests.get(doaj_api)
    if not response.status_code == 200:
        return 'retry'
    
    else:
        data = response.json()
        if data == []:
            return False
        else:
            return True
    
