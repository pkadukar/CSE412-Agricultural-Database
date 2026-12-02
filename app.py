import streamlit as st
from database import get_connection

st.set_page_config(
    page_title="Agricultural Database",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 Global Agricultural Database")

st.markdown("""
Explore agricultural production, crop yield,
and harvested area across countries using
FAOSTAT data from 2018–2024.
""")

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM country")
countries = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM crop")
crops = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM observation")
observations = cursor.fetchone()[0]

cursor.close()
conn.close()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Countries", countries)
col2.metric("Crops", crops)
col3.metric("Observations", observations)
col4.metric("Years", "2018–2024")

st.divider()

st.subheader("Application Features")

st.markdown("""
- **Explore Data:** Filter agricultural records.
- **Analytics:** Compare countries and crop performance.
- **Manage Records:** Insert, update and delete records.
""")

st.caption("Data Source: FAOSTAT | CSE 412 Final Project")