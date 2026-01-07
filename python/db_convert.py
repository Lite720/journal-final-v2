"""Converts xls database to wanted JSON format
    ---
    Conversion is based on selected field for the purpose of O(1) search times.
    Conversion won't be threaded for simple sake.
"""

"""JSON of xls is a list, so lookup would be linear. 
With field based dicts this can create hash-based lookup.
The created dicts (one dict) can be stored in JSON.
E.g.
[ <- JSON format
    {
       "doi":
            {
                "xxxdoixxx": {
                    "a":...,
                    "b":...,
                    "c":...,
                    etc.
                }
                "xxxdoixxx": {
                    "a":...,
                    "b":...,
                    "c":...
                    etc.
                }
            } 
    }
]
"""


if __name__ == "__main__":
    import pandas as pd
    import jjson
    
    df = pd.read_csv('scopus\\unsri_scopus_db.csv')

    df.to_json('temps\\raw_unsri_scopus_db.json', orient = "records", indent = 2)
    
    raw_db = jjson.read_from_JSON('temps\\raw_unsri_scopus_db.json')
    
    clean_db_dict = {}
    for dic in raw_db:
        curr_doi = dic.get('DOI')        
        if not curr_doi or curr_doi == '':
            continue
        clean_db_dict[f'{curr_doi.lower()}'] = dic
        
    jjson.list_to_JSON([clean_db_dict],'temps\\doi_unsri_scopus_db')
    