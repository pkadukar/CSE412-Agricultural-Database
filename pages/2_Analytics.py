import streamlit as st
import pandas as pd
import plotly.express as px
from contextlib import closing
from database import get_connection

st.set_page_config(
    page_title="Analytics | AgriScope",
    page_icon="📈",
    layout="wide"
)

PALETTE = ["#173F30", "#347A4F", "#8BAE66", "#C19A49",
           "#568B95", "#9C6B56", "#56705A", "#A9B86E"]

# Header
st.markdown("""
<div style="
    background: linear-gradient(120deg, #173F30, #347A4F);
    padding: 25px 30px;
    border-radius: 14px;
    margin-bottom: 25px;
">
    <p style="color: #BCE3A2; letter-spacing: 2px;">
        AGRISCOPE / ANALYTICS
    </p>
    <h1 style="color: white; margin: 0;">
        Agricultural Analytics
    </h1>
    <p style="color: #D5E8D8;">
        Compare countries, follow trends and spot
        growth and risk across crops.
    </p>
</div>
""", unsafe_allow_html=True)


# Database helper
def query(sql, params=None):
    with closing(get_connection()) as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            rows = cursor.fetchall()
            columns = [col[0] for col in cursor.description]
    return pd.DataFrame(rows, columns=columns)


def style(fig, height=380):
    fig.update_layout(
        paper_bgcolor="#FAFBF7",
        plot_bgcolor="#FAFBF7",
        font_color="#173F30",
        margin=dict(l=20, r=20, t=20, b=20),
        height=height
    )
    fig.update_yaxes(gridcolor="#DFE8DD")
    return fig


JOINS = """
FROM observation o
JOIN country c ON c.country_id = o.country_id
JOIN crop k ON k.crop_id = o.crop_id
JOIN element e ON e.element_id = o.element_id
"""

# Filter options
all_countries = query(
    "SELECT country_name FROM country ORDER BY country_name"
)["country_name"].tolist()
all_crops = query(
    "SELECT crop_name FROM crop ORDER BY crop_name"
)["crop_name"].tolist()
all_metrics = query(
    "SELECT element_name FROM element ORDER BY element_id"
)["element_name"].tolist()

if not all_countries or not all_crops or not all_metrics:
    st.info("No agricultural data is available.")
    st.stop()


# Sidebar filters
st.sidebar.divider()
st.sidebar.header("Analytics Filters")

crop = st.sidebar.selectbox("Crop Variety", all_crops)

metric = st.sidebar.selectbox(
    "Agricultural Metric",
    all_metrics,
    index=all_metrics.index("Production")
    if "Production" in all_metrics else 0
)

year = st.sidebar.selectbox("Comparison Year", list(range(2024, 2017, -1)))

countries = st.sidebar.multiselect(
    "Countries",
    options=all_countries,
    default=all_countries
)

st.sidebar.caption(
    "The crop, metric and countries apply to the first two tabs. "
    "The third tab compares all crops."
)

if not countries:
    st.info("Select at least one country in the sidebar.")
    st.stop()


tab1, tab2, tab3 = st.tabs([
    "Compare countries",
    "Trends over time",
    "Growth and risk"
])


with tab1:
    ranking = query(f"""
        SELECT RANK() OVER (ORDER BY o.value DESC)::int AS rank,
               c.country_name AS country,
               o.value::float8 AS value,
               o.unit,
               ROUND(100.0 * o.value / SUM(o.value) OVER (), 1)::float8
                   AS share_pct
        {JOINS}
        WHERE k.crop_name = %s AND e.element_name = %s
          AND o.year = %s AND c.country_name = ANY(%s)
        ORDER BY rank
    """, (crop, metric, year, countries))

    if ranking.empty:
        st.info("No records match your current filters.")
    else:
        unit = ranking["unit"].iloc[0]
        col1, col2, col3 = st.columns(3)
        col1.metric("Top country", ranking["country"].iloc[0], border=True)
        col2.metric(
            f"Top {metric.lower()} ({unit})",
            f"{ranking['value'].iloc[0]:,.0f}",
            border=True
        )
        col3.metric("Countries compared", len(ranking), border=True)

        st.subheader(f"{crop}: {metric} by country, {year}")
        left, right = st.columns([3, 2])

        fig = px.bar(
            ranking, x="country", y="value", color="country",
            labels={"country": "Country", "value": f"{metric} ({unit})"},
            color_discrete_sequence=PALETTE
        )
        fig.update_layout(showlegend=False)
        left.plotly_chart(style(fig), width="stretch")

        # A share of yield is not meaningful, so only show it for totals
        if metric != "Yield":
            pie = px.pie(
                ranking, names="country", values="value", hole=0.5,
                color_discrete_sequence=PALETTE
            )
            right.plotly_chart(style(pie), width="stretch")
        else:
            right.info("Share of total is shown for area and production only.")

        table = ranking.rename(columns={
            "rank": "Rank", "country": "Country", "value": "Value",
            "unit": "Unit", "share_pct": "Share (%)"
        })
        if metric == "Yield":
            table = table.drop(columns="Share (%)")
        st.dataframe(
            table.style.format({"Value": "{:,.2f}"}),
            width="stretch", hide_index=True
        )


with tab2:
    trend = query(f"""
        SELECT c.country_name AS country, o.year,
               o.value::float8 AS value, o.unit,
               ROUND(100.0 * (o.value - LAG(o.value) OVER w)
                     / LAG(o.value) OVER w, 2)::float8 AS yoy_pct
        {JOINS}
        WHERE k.crop_name = %s AND e.element_name = %s
          AND c.country_name = ANY(%s)
        WINDOW w AS (PARTITION BY o.country_id ORDER BY o.year)
        ORDER BY c.country_name, o.year
    """, (crop, metric, countries))

    if trend.empty:
        st.info("No records match your current filters.")
    else:
        unit = trend["unit"].iloc[0]

        st.subheader(f"{crop}: {metric} over time")
        fig = px.line(
            trend, x="year", y="value", color="country", markers=True,
            labels={"year": "Year", "value": f"{metric} ({unit})",
                    "country": "Country"},
            color_discrete_sequence=PALETTE
        )
        fig.update_xaxes(dtick=1, showgrid=False)
        st.plotly_chart(style(fig), width="stretch")

        st.subheader("Year-over-year change (%)")
        fig = px.bar(
            trend.dropna(subset=["yoy_pct"]),
            x="year", y="yoy_pct", color="country", barmode="group",
            labels={"year": "Year", "yoy_pct": "Change (%)",
                    "country": "Country"},
            color_discrete_sequence=PALETTE
        )
        fig.update_xaxes(dtick=1)
        st.plotly_chart(style(fig), width="stretch")

        if metric != "Yield":
            st.subheader(f"Combined {metric.lower()} of the selected countries")
            combined = trend.groupby("year", as_index=False)["value"].sum()
            fig = px.area(
                combined, x="year", y="value",
                labels={"year": "Year", "value": f"{metric} ({unit})"},
                color_discrete_sequence=["#347A4F"]
            )
            fig.update_xaxes(dtick=1, showgrid=False)
            st.plotly_chart(style(fig, 320), width="stretch")



with tab3:
    st.subheader(f"Average yearly growth of {metric.lower()}, 2018 to 2024")
    growth = query(f"""
        SELECT c.country_name AS country, k.crop_name AS crop,
               ROUND(100 * (POWER(
                   MAX(o.value) FILTER (WHERE o.year = 2024) /
                   NULLIF(MAX(o.value) FILTER (WHERE o.year = 2018), 0),
                   1.0 / 6) - 1), 2)::float8 AS growth_pct
        {JOINS}
        WHERE e.element_name = %s AND c.country_name = ANY(%s)
        GROUP BY 1, 2
        ORDER BY 1, 2
    """, (metric, countries))

    if growth.empty:
        st.info("No records match your current filters.")
    else:
        fig = px.bar(
            growth, x="country", y="growth_pct", color="crop",
            barmode="group",
            labels={"country": "Country", "growth_pct": "Growth (% per year)",
                    "crop": "Crop"},
            color_discrete_sequence=PALETTE
        )
        st.plotly_chart(style(fig), width="stretch")

    st.divider()
    st.subheader("Yield stability")
    st.caption("Variation is the spread of yearly yields relative to the "
               "average. Lower values mean steadier yields.")
    stability = query(f"""
        SELECT c.country_name AS country, k.crop_name AS crop,
               ROUND(AVG(o.value), 1)::float8 AS mean_yield,
               ROUND(100 * STDDEV_SAMP(o.value) / AVG(o.value), 2)::float8
                   AS variation_pct
        {JOINS}
        WHERE e.element_name = 'Yield' AND c.country_name = ANY(%s)
        GROUP BY 1, 2
        ORDER BY 4 DESC
    """, (countries,))

    if not stability.empty:
        fig = px.bar(
            stability, x="country", y="variation_pct", color="crop",
            barmode="group",
            labels={"country": "Country", "variation_pct": "Variation (%)",
                    "crop": "Crop"},
            color_discrete_sequence=PALETTE
        )
        st.plotly_chart(style(fig), width="stretch")

    st.divider()
    st.subheader("Large year-over-year drops")
    threshold = st.slider("Show drops larger than (%)", 5, 30, 10)

    drops = query("""
        WITH p AS (
            SELECT o.country_id, o.crop_id, o.year, o.value,
                   LAG(o.value) OVER (
                       PARTITION BY o.country_id, o.crop_id ORDER BY o.year
                   ) AS prev
            FROM observation o
            JOIN element e ON e.element_id = o.element_id
            WHERE e.element_name = %s
        )
        SELECT c.country_name AS country, k.crop_name AS crop, p.year,
               p.prev::float8 AS previous, p.value::float8 AS current,
               ROUND(100.0 * (p.value - p.prev) / p.prev, 1)::float8
                   AS change_pct
        FROM p
        JOIN country c ON c.country_id = p.country_id
        JOIN crop k ON k.crop_id = p.crop_id
        WHERE p.value < p.prev * (1 - %s / 100.0)
          AND c.country_name = ANY(%s)
        ORDER BY change_pct
    """, (metric, threshold, countries))

    if drops.empty:
        st.success(
            f"No {metric.lower()} drops larger than {threshold}% "
            "for the selected countries."
        )
    else:
        st.dataframe(
            drops.rename(columns={
                "country": "Country", "crop": "Crop", "year": "Year",
                "previous": "Previous year", "current": "This year",
                "change_pct": "Change (%)"
            }).style.format({
                "Previous year": "{:,.2f}", "This year": "{:,.2f}",
                "Change (%)": "{:.1f}", "Year": "{:.0f}"
            }),
            width="stretch", hide_index=True
        )

st.divider()

st.caption("AgriScope | FAOSTAT | CSE 412 Database Management")
