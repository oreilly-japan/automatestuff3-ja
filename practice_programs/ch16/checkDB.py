# 演習プログラム 16.14.1   猫の予防接種チェッカー

import sqlite3

conn = sqlite3.connect('sweigartcats-original.db', isolation_level=None)

cat_vacs = {}
cat_names = {}

for rowid, name in conn.execute('SELECT rowid, name FROM cats'):
    cat_names[rowid] = name
    cat_vacs[rowid] = set()

for cat_id, vaccine in conn.execute('''
  SELECT cat_id, vaccine FROM vaccinations
  WHERE vaccine in ("rabies", "FeLV", "FVRCP")
'''):
    cat_vacs[cat_id].add(vaccine)

print('ワクチン未接種の猫')    
VACCINES = {"rabies", "FeLV", "FVRCP"}
    
for cat_id, vac in cat_vacs.items():
    if len(vac) != 3:
        print(f'{cat_names[cat_id]}, 未接種: {", ".join(VACCINES - vac)}')

print()        
print('ワクチン接種日が誕生日より前')
for name, bdate, vaccine, vdate in conn.execute('''
  SELECT name, birthdate, vaccine, date_administered
  FROM cats INNER JOIN vaccinations ON cats.rowid = vaccinations.cat_id
  WHERE birthdate > date_administered
'''):
    print(f'{name} 誕生日:{bdate}, ワクチン:{vaccine}, 接種日:{vdate}')
