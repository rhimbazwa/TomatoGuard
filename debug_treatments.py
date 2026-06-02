import mysql.connector

conn = mysql.connector.connect(host='localhost', user='root', password='', database='tomato_db')
cur = conn.cursor(dictionary=True)

cur.execute('SELECT disease FROM treatments')
treatments = cur.fetchall()
print('=== TREATMENTS IN DB ===')
for t in treatments:
    print(f'  [{t["disease"]}]')

cur.execute('SELECT DISTINCT predicted_class FROM predictions LIMIT 10')
preds = cur.fetchall()
print('\n=== RECENT PREDICTION CLASS NAMES ===')
if not preds:
    print('  (no predictions yet)')
for p in preds:
    print(f'  [{p["predicted_class"]}]')

t_names = {t['disease'] for t in treatments}
print('\n=== MATCH CHECK ===')
for p in preds:
    match = p['predicted_class'] in t_names
    print(f'  {p["predicted_class"]} -> {"MATCH" if match else "NO MATCH !!!"}')

cur.close()
conn.close()
