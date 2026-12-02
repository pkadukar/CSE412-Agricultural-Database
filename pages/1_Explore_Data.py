import streamlit as st
import pandas as pd
from database import get_connection

st.set_page_config(
    page_title="Explore Data",
    layout="wide"
)

st.title("Explore Agricultural Data")
st.write("Filter and explore agricultural records.")

# Connect to PostgreSQL
conn = get_connection()

# Retrieve data using SQL joins
query = """
SELECT
    c.country_name AS country,
    k.crop_name AS crop,
    e.element_name AS metric,
    o.year,
    o.value,
    o.unit
FROM observation o
JOIN country c ON o.country_id = c.country_id
JOIN crop k ON o.crop_id = k.crop_id
JOIN element e ON o.element_id = e.element_id
ORDER BY o.year;
"""

df = pd.read_sql_query(query, conn)
conn.close()

# Filters
st.sidebar.header("Data Filters")

countries = st.sidebar.multiselect(
    "Select Countries",
    options=sorted(df["country"].unique()),
    default=sorted(df["country"].unique())
)

crops = st.sidebar.multiselect(
    "Select Crops",
    options=sorted(df["crop"].unique()),
    default=sorted(df["crop"].unique())
)

metric = st.sidebar.selectbox(
    "Select Metric",
    options=sorted(df["metric"].unique())
)

year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=2018,
    max_value=2024,
    value=(2018, 2024)
)

# Apply filters
filtered_df = df[
    (df["country"].isin(countries)) &
    (df["crop"].isin(crops)) &
    (df["metric"] == metric) &
    (df["year"].between(year_range[0], year_range[1]))
]

# Display results
st.metric("Matching Records", len(filtered_df))

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# Download results
st.download_button(
    label="Download CSV",
    data=filtered_df.to_csv(index=False),
    file_name="agricultural_data.csv",
    mime="text/csv"
)