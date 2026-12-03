import streamlit as st
from contextlib import closing
from database import get_connection

st.set_page_config(
    page_title="AgriScope",
    page_icon="🌱",
    layout="wide"
)

# Hero banner
st.markdown("""
<div style="
    background: linear-gradient(120deg, #173F30, #347A4F);
    padding: 40px;
    border-radius: 16px;
    color: white;
    margin-bottom: 30px;
">
    <p style="color: #C1D9CB; letter-spacing: 2px;">
        AGRICULTURAL INTELLIGENCE PLATFORM
    </p>
    <h1 style="color: white; font-size: 48px; margin: 0;">
        🌱 AgriScope
    </h1>
    <h3 style="color: #D5E8D8;">
        Explore. Compare. Understand.
    </h3>
    <p style="color: #D5E8D8;">
        A centralized platform for exploring agricultural
        performance across countries, crops and years,
        with AI-powered insights through natural-language queries.
    </p>
    <p style="color: #BCE3A2; font-size: 13px;">
        FAOSTAT DATA &nbsp; • &nbsp; 2018–2024
        &nbsp; • &nbsp; AI-POWERED
    </p>
</div>
""", unsafe_allow_html=True)


# Retrieve live database statistics
with closing(get_connection()) as conn:
    with conn.cursor() as cursor:

        cursor.execute("SELECT COUNT(*) FROM country")
        countries = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM crop")
        crops = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM observation")
        observations = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(DISTINCT year) FROM observation"
        )
        years = cursor.fetchone()[0]


# Dataset overview
st.subheader("Dataset at a glance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("🌍 Countries", countries, border=True)
col2.metric("🌾 Crop Varieties", crops, border=True)
col3.metric("📊 Observations", observations, border=True)
col4.metric("📅 Years Covered", years, border=True)

st.divider()


# Navigation cards
st.subheader("Explore the platform")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("### 🔍 Explore Data")
        st.write(
            "Discover agricultural records using "
            "country, crop, metric and year filters."
        )
        st.page_link(
            "pages/1_Explore_Data.py",
            label="Explore dataset →"
        )

with col2:
    with st.container(border=True):
        st.markdown("### 📈 Analytics")
        st.write(
            "Compare agricultural performance "
            "and discover historical trends."
        )
        st.page_link(
            "pages/2_Analytics.py",
            label="View analytics →"
        )


col3, col4 = st.columns(2)

with col3:
    with st.container(border=True):
        st.markdown("### 🗂️ Manage Records")
        st.write(
            "Insert, update and delete agricultural "
            "records directly in the database."
        )
        st.page_link(
            "pages/3_Manage_Records.py",
            label="Manage database →"
        )

with col4:
    with st.container(border=True):
        st.markdown("### 🤖 AI Assistant")
        st.write(
            "Ask agricultural questions in natural language "
            "and receive database-driven answers using Google Gemini."
        )
        st.page_link(
            "pages/4_AI_Assistant.py",
            label="Ask AgriScope →"
        )

st.divider()

st.caption(
    "AgriScope | FAOSTAT | PostgreSQL | Google Gemini | "
    "CSE 412 Database Management"
)
