import mysql.connector

try:
    conn = mysql.connector.connect(host='localhost', user='root', password='', database='tomato_db')
    cur = conn.cursor()
    # Add columns if they don't exist
    cols = [
        "description_rw TEXT",
        "treatment_rw TEXT",
        "prevention_rw TEXT"
    ]
    for col in cols:
        try:
            cur.execute(f"ALTER TABLE treatments ADD COLUMN {col}")
            print(f"Added column: {col}")
        except mysql.connector.Error as err:
            if err.errno == 1060: # Duplicate column name
                print(f"Column already exists: {col}")
            else:
                print(f"Error adding {col}: {err}")
    conn.commit()
    cur.close()
    conn.close()
    print("Migration complete.")
except Exception as e:
    print(f"Connection failed: {e}")
