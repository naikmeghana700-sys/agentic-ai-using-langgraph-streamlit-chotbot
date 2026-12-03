import sqlite3
import glob
import os

print("CHECKING DATABASE FILES")

for file in glob.glob("*.sqlite*"):
    print("\nDatabase:", file)
    print("Size:", os.path.getsize(file), "bytes")

    db = sqlite3.connect(file)
    cursor = db.cursor()

    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table'
    """)

    tables = cursor.fetchall()

    if tables:
        print("Tables found:")
        for table in tables:
            print(table[0])
    else:
        print("No tables found.")

    db.close()
