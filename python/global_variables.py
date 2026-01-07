"""Global variables for dosen ID and such."""

class Global:
    def __init__(self):
        self.id_dosen = None
        self.scopusID = None
        self.scholarID = None
        self.mysql = {
            "host": "", # <- sql stuff
            "user": "",
            "password": "",
            "database": "",
            "auth_plugin": '' 
        }

global_var = Global()