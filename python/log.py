"""🧾Logs append text to the end of log or log_debug txt.
        call `INFO`, `WARNING`, and `DEBUG` accept strings,
    format of which appended are hardcoded.
"""

import inspect
def RESET():
    """Removes both log.txt and log_debug.txt"""
    import os
    try: os.remove('log.txt')
    except: ...
    try: os.remove('log_debug.txt')
    except: ...

def refrencedModule(root_file_name = 'app'):
    """Use `refrencedModule()[0]` for module name
        or `refrencedModule()[1]` for linenumber"""
    previous_frame = inspect.currentframe().f_back.f_back
    # double f_back because this method counts as a frame block
    info_previous_frame = inspect.getframeinfo(previous_frame)
    
    name_of_module = info_previous_frame.filename.split(root_file_name)
    line_of_reference = info_previous_frame.lineno
    
    if name_of_module and line_of_reference:
        return name_of_module[1], line_of_reference
    
def INFO(string: str):
    """Appends new line of `INFO` log, which only logs name of module triggered to log.txt
        * Args (str): String"""
    #with open('log.txt', '+a', encoding="utf-8") as log:
    #    log.write(f'[INFO] [{refrencedModule()[0]}]: {string}\n')
    
def WARNING(string: str):
    """Appends double lines before and after of `WARNING` log with module name of triggered, 
    and line number to log.txt
        * Args (str): String"""
    #with open('log.txt', '+a', encoding="utf-8") as log:
    #    log.write(f'\n[WARNING] [{refrencedModule()[0]}] ln {refrencedModule()[1]}: {string}\n\n')

def DEBUG(string: str):
    """Appends new line of `DEBUG` log with module name of triggered, and line number to log_debug.txt
    * Args (str): String"""
    print(f'[DEBUG] [{refrencedModule()[0]}] ln {refrencedModule()[1]}: {string}')
    #with open('log_debug.txt', '+a', encoding="utf-8") as log:
    #    log.write(f'[DEBUG] [{refrencedModule()[0]}] ln {refrencedModule()[1]}: {string}\n')