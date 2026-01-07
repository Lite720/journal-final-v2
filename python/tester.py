from submit.msql_get import Connector
from global_variables import global_var
query = """
        SELECT `id_karya_ilmiah`
        FROM karya_ilmiah
        WHERE doi = %s
    """
    
values = ('10.1038/s41598-023-40965-1',)

conn = Connector().conn
cursor = conn.cursor()
cursor.execute(query, values)
id_karya_ilmiah = cursor.fetchall()[0][0]

query = """
        SELECT `id_karya_ilmiah_dosen`
        FROM karya_ilmiah_dosen
        WHERE id_karya_ilmiah = %s
        AND id_dosen = %s
    """
    
values = (id_karya_ilmiah, 'b6e80da8-91b5-4351-80dd-18c86af46d05')

conn = Connector().conn
cursor = conn.cursor()
cursor.execute(query, values)
foo = cursor.fetchall()
if foo == []:
    foo = str(foo[0][0])
    if foo == id_karya_ilmiah:
        print('im a match')
else:
    ...

cursor.close()
conn.close()

print(id_karya_ilmiah)
print(foo)