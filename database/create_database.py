# Step 3: create the SQLite database, make the table and add the records
import os
import sqlite3
import pandas as pd

folder = os.path.dirname(__file__)
csv_file = os.path.join(folder, "..", "data_processing", "penguins_clean.csv")
db_file = os.path.join(folder, "penguins.db")

df = pd.read_csv(csv_file)

conn = sqlite3.connect(db_file)
cur = conn.cursor()

# start fresh so running the script twice does not duplicate the data
cur.execute("DROP TABLE IF EXISTS penguins")

cur.execute("""
    CREATE TABLE penguins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        species TEXT,
        island TEXT,
        bill_length_mm REAL,
        bill_depth_mm REAL,
        flipper_length_mm INTEGER,
        body_mass_g INTEGER,
        sex TEXT,
        year INTEGER
    )
""")

# add every row from the csv
for row in df.values.tolist():
    cur.execute("""
        INSERT INTO penguins (species, island, bill_length_mm, bill_depth_mm,
                              flipper_length_mm, body_mass_g, sex, year)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, row)

conn.commit()

cur.execute("SELECT COUNT(*) FROM penguins")
print("Database created with", cur.fetchone()[0], "records")
conn.close()
