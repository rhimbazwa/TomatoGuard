import mysql.connector
conn = mysql.connector.connect(host='localhost', user='root', password='', database='tomato_db')
cur = conn.cursor()
cur.execute("UPDATE predictions SET predicted_class = REPLACE(predicted_class, '___', '_')")
conn.commit()
cur.close()
conn.close()
print("Fixed predictions table.")
