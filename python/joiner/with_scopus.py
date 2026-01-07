"""Finds appropriate fields to fill base dict."""

import log
def fill(scopus_dict: dict):
    """scopus_dict shold be clean_raw_scopus."""
    filled_dict = {}
    filled_dict['signature'] = ['scopus']
    filled_dict['type'] = scopus_dict.get('subtypeDescription')
    filled_dict['title'] = scopus_dict.get('title').replace('\u2010', '-')
    filled_dict['nama_jurnal'] = scopus_dict.get('publicationName')
    filled_dict['sourceid'] = scopus_dict.get('source_id')
    filled_dict['cover_date'] = scopus_dict.get('coverDate')
    filled_dict['doi'] = scopus_dict.get('doi')
    filled_dict['scopus_eid'] = scopus_dict.get('eid')
    filled_dict['issn'] = scopus_dict.get('issn')
    filled_dict['eissn'] = scopus_dict.get('eIssn')
    return filled_dict