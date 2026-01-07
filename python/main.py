

#import scopus.get_author_works


if __name__ == "__main__":
    
    
    import log
    log.RESET()
    log.INFO('Running main.py as is.')
    import scopus.init
    import sys
    from global_variables import global_var
    
    scholarID = sys.argv[1]
    scopusID = int(sys.argv[2])
    dosenID = sys.argv[3]

    """For now, use fake scholarID because it won't be used.
    Use dummy dosenID to simulate real conditions."""
    
    """For testing using project managers id."""

    
    """Mysql connection args"""
    host="" # <- sql stuff setup first ⚠️
    user=""
    password=""
    database=""
    
    global_var.scopusID = scopusID
    global_var.id_dosen = dosenID
    global_var.mysql['host'] = host
    global_var.mysql['user'] = user
    global_var.mysql['password'] = password
    global_var.mysql['database'] = database
    
    log.DEBUG("PHASE 1")
    log.INFO(f'Retrieving from scopus module using AUID/scopusID {global_var.scopusID}')
    log.DEBUG('Creating Scopus object')
    from scopus import Scopus
    Scopus(global_var.scopusID)
    
    log.DEBUG("PHASE 2")
    log.INFO("Calling Joiner object")
    log.DEBUG('Creating Joiner object')
    from joiner import Joiner
    Joiner()
    
    log.DEBUG("PHASE 3")
    log.INFO("Calling Submit object")
    log.DEBUG('Creating Submit object')
    from submit import Submit
    Submit()
    
    log.DEBUG("DONE")
    log.DEBUG("DONE")
    log.DEBUG("DONE")
