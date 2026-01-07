
import datetime
import mysql.connector
import pandas as pd
from json import loads, dumps
"""There are six tables that needs to be combined
dfn for n is the table count"""
path = "Daftar Rumpun, Pohon, dan Cabang Ilmu (Diperbarui 05 Juni 2024).xlsx"

xlsx = pd.ExcelFile(path)
df1 = pd.read_excel(xlsx, "Table 1",skiprows=1)
df2 = pd.read_excel(xlsx, "Table 2",skiprows=1)
df3 = pd.read_excel(xlsx, "Table 3",skiprows=1)
df4 = pd.read_excel(xlsx, "Table 4",skiprows=1)
df5 = pd.read_excel(xlsx, "Table 5",skiprows=1)
df6 = pd.read_excel(xlsx, "Table 6",skiprows=1)


dfs = pd.concat([df1, df2, df3, df4, df5, df6], axis=0, join='outer', ignore_index=True)

result = dfs.to_json(orient="split")
parsed = loads(result)
parsed = parsed['data']

len_parsed = len(parsed)
print("length of parsed data:", len_parsed)

data = dumps(parsed, indent=4) 
with open("temp.json", "w") as f:
    f.write(data)
    
## Connecting
conn = mysql.connector.connect(
            host = "db.lppm-unsri.org",
            user = "lppm_dev",
            password = "lppmdb-dev924",
            database = "database_lppm",
            auth_plugin = 'caching_sha2_password'
            )

for i, rows in enumerate(parsed):
    print(rows)
    
    query = """
            INSERT INTO `bidang_ilmu`
            (id_bidang_ilmu , rumpun_ilmu, rumpun_ilmu_inggris, pohon_ilmu,
            pohon_ilmu_inggris, cabang_ilmu, cabang_ilmu_inggris, created_at, updated_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

    created_at = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    if rows[3] == None:
        rows[3] = "-"
    
    values = (
        i+1,
        rows[0],
        rows[1],
        rows[2],
        rows[3],
        rows[4],
        rows[5],
        created_at,
        created_at,
    )
    
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    
    print("commit at: ",i)
    
cursor.close()
conn.close()