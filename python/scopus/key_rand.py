"Reads from all the keys in keys.txt and randomizes between all of them."

import random
import log

class Key_rand:
    def __init__(self):
        with open('scopus/keys.txt','r') as text_file:
            log.DEBUG('Reading scopus/keys.txt')
            keys_list = text_file.readlines()
            print(f"keys_list {keys_list}")
            self.key_selected = random.choice(keys_list)
            log.DEBUG(f'{self.key_selected} selected as Pyblio key')
            log.INFO(f'{self.key_selected} selected as Pyblio key.')
        
    
    def retry(self):
        log.INFO('Resuffling Pyblio keys due to failed Pyblio key.')
        try:
            with open('scopus/keys.txt','r') as text_file:
                log.DEBUG('Reading scopus/keys.txt again due to failed Pyblio key')
                keys_list = text_file.readlines()
                self.key_selected = random.choice(keys_list)
                log.DEBUG(f'{self.key_selected} selected as Pyblio key')
                log.INFO(f'{self.key_selected} selected as Pyblio key.')
        
        except Exception as e:
            log.WARNING('Error from Key_rand init, please reconfigure.')
            ...
        
selector = Key_rand()