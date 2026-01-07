"""JJSON, functions for simple JSON JSONING to store in temp.
* scopus_to_JSON()
* list_to_JSON()"""

import json
import log
def scopus_to_JSON(arg: object, path: str, indent: int = 2):
    """Pass Scopus object and pandas wraps it well. No .json for path"""
    log.INFO(f'Writting to {path}')
    import pandas as pd
    log.DEBUG('Passing through scopus_to_JSON')
    log.DEBUG(f'Writting to {path}')
    df = pd.DataFrame(arg.results)
    df.to_json(f'{path}.json', indent = indent, orient='records')
    
def list_to_JSON(arg: list, path: str, indent: int = 2):
    """Arguments are list objects and path, no .json for path"""
    log.INFO(f'Writting to {path}')
    log.DEBUG('Passing through list_to_JSON')
    log.DEBUG(f'Writting to {path}')
    with open(f'{path}.json','w') as file:
        json.dump(arg, fp = file, indent = indent)
    
def read_from_JSON(path: str):
    """Loads JSON from given path, use .json for path"""
    #log.INFO(f'Reading {path}')
    log.DEBUG(f'Reading {path}, passing through read_from_JSON')
    with open(f'{path}', 'r') as file:
        return json.load(file)