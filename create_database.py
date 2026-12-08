import pandas as pd
import sqlite3

# Step 1: Read CSV file
df = pd.read_csv("drugs.csv")

# Step 2: Connect to SQLite database
conn = sqlite3.connect("drug_database.db")

# Step 3: Store data in interaction table
df.to_sql(
    "interactions",
    conn,
    if_exists="replace",
    index=False
)

# Step 4: Retrieve interaction records
result = pd.read_sql_query(
    "SELECT * FROM interactions",
    conn
)

# Step 5: Display results
print("Interaction table created successfully!")
print("Total records:", len(result))
print("Column names:", result.columns.tolist())

# Step 6: Close connection
conn.close()