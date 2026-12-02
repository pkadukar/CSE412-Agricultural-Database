import streamlit as st
import pandas as pd
import plotly.express as px
from contextlib import closing
from database import get_connection

st.set_page_config(
    page_title="Explore Data | AgriScope",
    page_icon="🔍",
    layout="wide"
)

# Header
st.markdown("""
<div style="
    background: linear-gradient(120deg, #173F30, #347A4F);
    padding: 25px 30px;
    border-radius: 14px;
    margin-bottom: 25px;
">
    <p style="color: #BCE3A2; letter-spacing: 2px;">
        AGRISCOPE / DATA EXPLORER
    </p>
    <h1 style="color: white; margin: 0;">
        Explore Agricultural Data
    </h1>
    <p style="color: #D5E8D8;">
        Discover agricultural patterns across
        countries, crops and years.
    </p>
</div>
""", unsafe_allow_html=True)


# Retrieve database records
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
ORDER BY o.year, c.country_name, k.crop_name;
"""

with closing(get_connection()) as conn:
    with conn.cursor() as cursor:
        cursor.execute(query)
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

df = pd.DataFrame(rows, columns=columns)

if df.empty:
    st.info("No agricultural observations are available.")
    st.stop()

df["value"] = pd.to_numeric(df["value"])


# Sidebar filters
st.sidebar.divider()
st.sidebar.header("Data Filters")

countries = st.sidebar.multiselect(
    "Countries",
    options=sorted(df["country"].unique()),
    default=sorted(df["country"].unique())
)

crops = st.sidebar.multiselect(
    "Crop Varieties",
    options=sorted(df["crop"].unique()),
    default=sorted(df["crop"].unique())
)

metric_options = sorted(df["metric"].unique())

metric = st.sidebar.selectbox(
    "Agricultural Metric",
    options=metric_options,
    index=metric_options.index("Production")
    if "Production" in metric_options else 0
)

year_range = st.sidebar.slider(
    "Year Range",
    min_value=2018,
    max_value=2024,
    value=(2018, 2024)
)

st.sidebar.caption(
    "Adjust the filters to explore the dataset."
)


# Apply filters
filtered_df = df[
    (df["country"].isin(countries)) &
    (df["crop"].isin(crops)) &
    (df["metric"] == metric) &
    (df["year"].between(year_range[0], year_range[1]))
].copy()


# Summary cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Matching Records",
    len(filtered_df),
    border=True
)

col2.metric(
    "Countries",
    filtered_df["country"].nunique(),
    border=True
)

col3.metric(
    "Crop Varieties",
    filtered_df["crop"].nunique(),
    border=True
)

col4.metric(
    "Metric",
    metric,
    border=True
)

if filtered_df.empty:
    st.info(
        "No records match your current filters. "
        "Try selecting different countries, crops or years."
    )
    st.stop()


# Trend visualization
st.subheader("Agricultural Trends")

unit = filtered_df["unit"].iloc[0]

filtered_df["series"] = (
    filtered_df["country"] + " | " +
    filtered_df["crop"]
)

fig = px.line(
    filtered_df.sort_values("year"),
    x="year",
    y="value",
    color="series",
    markers=True,
    labels={
        "year": "Year",
        "value": f"{metric} ({unit})",
        "series": "Country and Crop"
    },
    color_discrete_sequence=[
        "#173F30",
        "#347A4F",
        "#8BAE66",
        "#C19A49",
        "#568B95",
        "#9C6B56",
        "#56705A",
        "#A9B86E"
    ]
)

fig.update_layout(
    paper_bgcolor="#FAFBF7",
    plot_bgcolor="#FAFBF7",
    font_color="#173F30",
    legend_title_text="Country / Crop",
    margin=dict(l=20, r=20, t=20, b=20),
    height=400
)

fig.update_xaxes(
    dtick=1,
    showgrid=False
)

fig.update_yaxes(
    gridcolor="#DFE8DD"
)

st.plotly_chart(fig, use_container_width=True)


# Results table
st.divider()
st.subheader("Agricultural Records")

display_df = filtered_df[
    ["country", "crop", "metric", "year", "value", "unit"]
].rename(columns={
    "country": "Country",
    "crop": "Crop",
    "metric": "Metric",
    "year": "Year",
    "value": "Value",
    "unit": "Unit"
})

st.dataframe(
    display_df.style.format({
        "Value": "{:,.2f}",
        "Year": "{:.0f}"
    }),
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="Download Filtered Data (CSV)",
    data=display_df.to_csv(index=False),
    file_name="agriscope_agricultural_data.csv",
    mime="text/csv",
    icon=":material/download:"
)

st.divider()

st.caption(
    "AgriScope | FAOSTAT | CSE 412 Database Management"
)
