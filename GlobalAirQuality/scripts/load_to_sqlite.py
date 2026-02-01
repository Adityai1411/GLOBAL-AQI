import pandas as pd
import sqlite3

# Load cleaned data
df = pd.read_csv("data/clean_aqi.csv")

# Connect to SQLite database
conn = sqlite3.connect("aqi.db")

# Load table
df.to_sql("clean_aqi", conn, if_exists="replace", index=False)

conn.close()

print("✅ clean_aqi loaded into SQLite database (aqi.db)")
