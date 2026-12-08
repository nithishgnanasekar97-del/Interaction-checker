"Drug Interaction Checker"

Project Overview

The Drug Interaction Checker is a Python-based healthcare application developed using Streamlit and SQLite.

It allows users to enter two drug names and check for potential drug interactions available in the project's database.

Features

- Search interactions between two drugs.
- Display interaction severity.
- Show potential adverse drug reactions (ADRs).
- Explain the mechanism of interaction.
- Display recommended monitoring.
- Provide clinical references.
- User-friendly Streamlit dashboard.

Technologies Used

- Python
- Streamlit
- Pandas
- SQLite
- SQL

Project Files

- "app.py" – Main Streamlit application.
- "create_database.py" – Creates the SQLite database.
- "search_interaction.py" – Drug interaction search logic.
- "drugs.csv" – Drug interaction dataset.
- "drug_database.db" – SQLite database.

How to Run

1. Install the required Python libraries.
2. Create the database using "create_database.py".
3. Run the application:

streamlit run app.py

Disclaimer

This project is intended for educational and academic purposes only. Its interaction database may be incomplete and must not be used alone for clinical decisions. Always verify information using reliable clinical references.