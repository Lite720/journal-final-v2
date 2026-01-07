"""The mysql-connector object"""

import mysql.connector
from global_variables import global_var
class Connector:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host = global_var.mysql['host'],
            user = global_var.mysql['user'],
            password = global_var.mysql['password'],
            database = global_var.mysql['database'],
            auth_plugin = global_var.mysql['auth_plugin']
            )
        