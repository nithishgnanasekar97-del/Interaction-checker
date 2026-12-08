import streamlit as st
import sqlite3
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Drug Interaction Checker",
    page_icon="💊",
    layout="centered"
)

# Dashboard title
st.title("💊 Drug Interaction Checker")

st.markdown(
    "### Clinical Drug Safety Dashboard"
)

st.write(
    "Enter two drug names to check potential drug interactions, "
    "adverse effects, mechanisms and monitoring requirements."
)

st.divider()

# Drug inputs
col1, col2 = st.columns(2)

with col1:
    drug1 = st.text_input("Drug 1", placeholder="Enter first drug")

with col2:
    drug2 = st.text_input("Drug 2", placeholder="Enter second drug")

# Search button
if st.button("Check Interaction", use_container_width=True):

    if not drug1.strip() or not drug2.strip():
        st.warning("Please enter both drug names.")

    else:
        conn = sqlite3.connect("drug_database.db")

        query = """
        SELECT * FROM interactions
        WHERE
        (LOWER(drugs) = LOWER(?) AND
         LOWER(interacting_drug) = LOWER(?))
        OR
        (LOWER(drugs) = LOWER(?) AND
         LOWER(interacting_drug) = LOWER(?))
        """

        result = pd.read_sql_query(
            query,
            conn,
            params=(drug1.strip(), drug2.strip(),
                    drug2.strip(), drug1.strip())
        )

        conn.close()

        if not result.empty:
         st.success("Interaction Found!")

    for _, row in result.iterrows():

        st.subheader("💊 Interaction Details")

        st.markdown("### 1. Severity")
        severity = row["severity"].strip().lower()

        if severity == "major":
            st.error("🔴 MAJOR INTERACTION")

        elif severity == "moderate":
          st.warning("🟠 MODERATE INTERACTION")

        elif severity == "minor":
          st.success("🟢 MINOR INTERACTION")

        else:
         st.info(row["severity"])

        st.markdown("### 2. Potential Adverse Drug Reaction")
        st.info(row["potential_adr"])

        st.markdown("### 3. Mechanism")
        st.success("Mechanism of interaction:")
        st.write(row["mechanism"])

        st.markdown("### 4. Monitoring")
        st.warning("Recommended monitoring:")
        st.write(row["monitoring"])

        st.markdown("### 5. Clinical Reference")
        st.caption("Source of interaction information:")
        st.write(row["reference"])

        st.warning(
            "Verify this interaction using reliable "
            "clinical references before clinical use."
        )

else:
    st.info("No matching interaction found in this database.")

st.divider()

st.divider()

st.warning(
    "⚠️ IMPORTANT MEDICAL DISCLAIMER"
)

st.write(
    "This application is developed for educational and academic purposes only. "
    "The interaction information may be incomplete. "
    "Always verify drug interactions using trusted clinical references. "
    "Do not use this application alone to make patient-care decisions."
)