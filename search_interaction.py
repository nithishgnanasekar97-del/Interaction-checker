import sqlite3
import pandas as pd

# Function to check drug interactions
def check_interaction(drug1, drug2):

    # Connect to database
    conn = sqlite3.connect("drug_database.db")

    # Search for both drug combinations
    query = """
    SELECT * FROM interactions
    WHERE
    (LOWER(drugs) = LOWER(?) AND LOWER(interacting_drug) = LOWER(?))
    OR
    (LOWER(drugs) = LOWER(?) AND LOWER(interacting_drug) = LOWER(?))
    """

    result = pd.read_sql_query(
        query,
        conn,
        params=(drug1, drug2, drug2, drug1)
    )

    conn.close()

    # Display result
    if result.empty:
        print("No matching interaction found in our database.")

    else:
        print("\nInteraction Found!")
        print(result.to_string(index=False))


# Get drug names from user
drug1 = input("Enter first drug: ")
drug2 = input("Enter second drug: ")

# Call the function
check_interaction(drug1, drug2)