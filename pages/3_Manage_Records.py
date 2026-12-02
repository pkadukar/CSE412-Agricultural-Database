import streamlit as st
import pandas as pd
import psycopg2
from contextlib import closing
from database import get_connection

st.set_page_config(
    page_title="Manage Records",
    layout="wide"
)

st.markdown("""
<div style="
    background: linear-gradient(120deg, #173F30, #347A4F);
    padding: 25px 30px;
    border-radius: 14px;
    margin-bottom: 25px;
">
    <p style="color: #BCE3A2; letter-spacing: 2px;">
        AGRISCOPE / DATABASE MANAGEMENT
    </p>
    <h1 style="color: white; margin: 0;">
        Manage Agricultural Records
    </h1>
    <p style="color: #D5E8D8;">
        Create, update and maintain agricultural records
        with integrated database validation.
    </p>
</div>
""", unsafe_allow_html=True)


# Database helper functions
def fetch_data(query, params=()):
    with closing(get_connection()) as conn:
        with conn.cursor() as cursor:
            cursor.execute(query, params)
            rows = cursor.fetchall()
            columns = [col[0] for col in cursor.description]
    return pd.DataFrame(rows, columns=columns)


def execute_query(query, params=()):
    with closing(get_connection()) as conn:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(query, params)


# Display success messages after refreshing
if "success_message" in st.session_state:
    st.success(st.session_state.pop("success_message"))


def refresh_with_message(message):
    st.session_state["success_message"] = message
    st.rerun()


# Retrieve reference tables
countries = fetch_data(
    "SELECT * FROM country ORDER BY country_name"
)

crops = fetch_data(
    "SELECT * FROM crop ORDER BY crop_name"
)

elements = fetch_data(
    "SELECT * FROM element ORDER BY element_name"
)

sources = fetch_data(
    "SELECT * FROM data_source ORDER BY source_name"
)

country_options = dict(
    zip(countries.country_name, countries.country_id)
)

crop_options = dict(
    zip(crops.crop_name, crops.crop_id)
)

element_options = dict(
    zip(elements.element_name, elements.element_id)
)

source_options = dict(
    zip(sources.source_name, sources.source_id)
)

units = {
    "Production": "t",
    "Yield": "kg/ha",
    "Area harvested": "ha"
}


insert_tab, update_tab, delete_tab = st.tabs(
    ["Insert Records", "Update Records", "Delete Records"],
    key="manage_records_tabs",
    on_change="rerun"
)


# INSERT OPERATIONS
with insert_tab:

    record_type = st.selectbox(
        "What would you like to add?",
        ["Observation", "Country", "Crop"]
    )

    if record_type == "Country":

        with st.form("add_country"):
            name = st.text_input("Country Name")
            code = st.text_input("M49 Area Code")
            submitted = st.form_submit_button("Add Country")

        if submitted:
            if not name.strip() or not code.strip():
                st.warning("Please complete all fields.")
            else:
                try:
                    execute_query("""
                        INSERT INTO country
                        (country_id, country_name, area_code_m49)
                        VALUES (
                            (SELECT COALESCE(MAX(country_id), 0) + 1
                             FROM country),
                            %s, %s
                        )
                    """, (name.strip(), code.strip()))

                    refresh_with_message("Country added successfully.")

                except psycopg2.Error as e:
                    st.error(str(e))

    elif record_type == "Crop":

        with st.form("add_crop"):
            name = st.text_input("Crop Name")
            code = st.text_input("CPC Item Code")
            submitted = st.form_submit_button("Add Crop")

        if submitted:
            if not name.strip() or not code.strip():
                st.warning("Please complete all fields.")
            else:
                try:
                    execute_query("""
                        INSERT INTO crop
                        (crop_id, crop_name, item_code_cpc)
                        VALUES (
                            (SELECT COALESCE(MAX(crop_id), 0) + 1
                             FROM crop),
                            %s, %s
                        )
                    """, (name.strip(), code.strip()))

                    refresh_with_message("Crop added successfully.")

                except psycopg2.Error as e:
                    st.error(str(e))

    else:

        with st.form("add_observation"):

            col1, col2 = st.columns(2)

            country = col1.selectbox(
                "Country", list(country_options)
            )

            crop = col2.selectbox(
                "Crop", list(crop_options)
            )

            metric = col1.selectbox(
                "Metric", list(element_options)
            )

            year = col2.number_input(
                "Year", 2018, 2024, 2024
            )

            value = col1.number_input(
                "Value", min_value=0.0, format="%.2f"
            )

            source = col2.selectbox(
                "Source", list(source_options)
            )

            note = st.text_input("Note")

            submitted = st.form_submit_button(
                "Insert Observation"
            )

        if submitted:

            try:
                execute_query("""
                    INSERT INTO observation
                    (observation_id, country_id, crop_id,
                     element_id, source_id, year,
                     value, unit, note)
                    VALUES (
                        (SELECT COALESCE(MAX(observation_id), 0) + 1
                         FROM observation),
                        %s, %s, %s, %s, %s, %s, %s, %s
                    )
                """, (
                    country_options[country],
                    crop_options[crop],
                    element_options[metric],
                    source_options[source],
                    int(year),
                    value,
                    units.get(metric),
                    note
                ))

                refresh_with_message(
                    "Observation inserted successfully."
                )

            except psycopg2.errors.UniqueViolation:
                st.error(
                    "This observation already exists. "
                    "Use Update Records instead."
                )

            except psycopg2.Error as e:
                st.error(str(e))


# Retrieve observations for update and delete
observations = fetch_data("""
    SELECT
        o.observation_id,
        c.country_name,
        k.crop_name,
        e.element_name,
        o.year,
        o.value,
        o.unit,
        o.note
    FROM observation o
    JOIN country c ON o.country_id = c.country_id
    JOIN crop k ON o.crop_id = k.crop_id
    JOIN element e ON o.element_id = e.element_id
    ORDER BY o.observation_id
""")

record_options = {}

for _, row in observations.iterrows():
    label = (
        f"{row['observation_id']} | "
        f"{row['country_name']} | "
        f"{row['crop_name']} | "
        f"{row['element_name']} | "
        f"{row['year']}"
    )

    record_options[label] = row.to_dict()


def manage_reference_record(record_type, action):

    if record_type == "Country":
        table = "country"
        id_column = "country_id"
        name_column = "country_name"
        code_column = "area_code_m49"
        code_label = "M49 Area Code"
        records = countries

    else:
        table = "crop"
        id_column = "crop_id"
        name_column = "crop_name"
        code_column = "item_code_cpc"
        code_label = "CPC Item Code"
        records = crops

    if records.empty:
        st.info(f"No {record_type.lower()} records available.")
        return

    options = {
        f"{row[name_column]} ({row[code_column]})": row.to_dict()
        for _, row in records.iterrows()
    }

    selected = st.selectbox(
        f"Select {record_type}",
        list(options),
        key=f"{action}_{table}_select"
    )

    record = options[selected]
    record_id = int(record[id_column])

    # UPDATE COUNTRY OR CROP
    if action == "update":

        with st.form(f"update_{table}_{record_id}"):

            new_name = st.text_input(
                f"{record_type} Name",
                value=record[name_column],
                max_chars=100
            )

            new_code = st.text_input(
                code_label,
                value=record[code_column],
                max_chars=3 if record_type == "Country" else 20
            )

            submitted = st.form_submit_button(
                f"Update {record_type}"
            )

        if submitted:

            new_name = new_name.strip()
            new_code = new_code.strip()

            if not new_name or not new_code:
                st.warning("Please complete all fields.")
                return

            if record_type == "Country":
                if not (
                    len(new_code) == 3
                    and new_code.isascii()
                    and new_code.isdigit()
                ):
                    st.warning(
                        "M49 code must contain exactly three digits."
                    )
                    return

            try:
                execute_query(f"""
                    UPDATE {table}
                    SET {name_column} = %s,
                        {code_column} = %s
                    WHERE {id_column} = %s
                """, (
                    new_name,
                    new_code,
                    record_id
                ))

                refresh_with_message(
                    f"{record[name_column]} ({record[code_column]}) "
                    "was successfully deleted from the database."
                )

            except psycopg2.errors.UniqueViolation:
                st.error(
                    "This code already belongs to another record."
                )

            except psycopg2.Error:
                st.error("Unable to update the record.")

    # DELETE COUNTRY OR CROP
    else:

        st.dataframe(
            pd.DataFrame([record]),
            hide_index=True
        )

        linked_records = fetch_data(f"""
            SELECT COUNT(*) AS total
            FROM observation
            WHERE {id_column} = %s
        """, (record_id,))

        count = int(linked_records.iloc[0]["total"])

        st.metric("Associated Observations", count)

        if count > 0:
            st.error(
                f"This {record_type.lower()} cannot be deleted "
                f"because it has {count} associated observations."
            )
            st.info(
                "Remove the associated observations before "
                "deleting this record."
            )
            return

        st.warning(
            f"Deleting this {record_type.lower()} is permanent."
        )

        confirm = st.checkbox(
            f"I confirm that I want to delete this {record_type.lower()}.",
            key=f"confirm_{table}_{record_id}"
        )

        if st.button(
            f"Delete {record_type}",
            key=f"delete_{table}_{record_id}",
            disabled=not confirm
        ):

            try:
                execute_query(f"""
                    DELETE FROM {table}
                    WHERE {id_column} = %s
                """, (record_id,))

                refresh_with_message(
                    f"{record_type} deleted successfully."
                )

            except psycopg2.errors.ForeignKeyViolation:
                st.error(
                    "This record is still referenced by observations."
                )

            except psycopg2.Error:
                st.error("Unable to delete the record.")

# UPDATE OPERATIONS
with update_tab:

    update_type = st.selectbox(
        "What would you like to update?",
        ["Observation", "Country", "Crop"],
        key="update_record_type"
    )

    st.subheader(f"Update an Existing {update_type}")

    if update_type != "Observation":
        manage_reference_record(update_type, "update")

    elif not record_options:
        st.info("No observations available.")

    else:
        selected = st.selectbox(
            "Select Observation",
            list(record_options),
            key="update_select"
        )

        record = record_options[selected]

        with st.form(
            f"update_form_{record['observation_id']}"
        ):

            new_value = st.number_input(
                f"Value ({record['unit']})",
                min_value=0.0,
                value=float(record["value"])
                if pd.notna(record["value"]) else 0.0,
                format="%.2f"
            )

            new_note = st.text_input(
                "Note",
                value=record["note"]
                if pd.notna(record["note"]) else ""
            )

            submitted = st.form_submit_button(
                "Update Observation"
            )

        if submitted:
            try:
                execute_query("""
                    UPDATE observation
                    SET value = %s,
                        note = %s
                    WHERE observation_id = %s
                """, (
                    new_value,
                    new_note,
                    int(record["observation_id"])
                ))

                refresh_with_message(
                    f"Observation {record['observation_id']} — "
                    f"{record['country_name']}, "
                    f"{record['crop_name']}, "
                    f"{record['element_name']}, "
                    f"{record['year']} — successfully updated to "
                    f"{new_value:,.2f} {record['unit']}."
                )

            except psycopg2.Error as e:
                st.error(str(e))


# DELETE OPERATIONS
with delete_tab:

    delete_type = st.selectbox(
        "What would you like to delete?",
        ["Observation", "Country", "Crop"],
        key="delete_record_type"
    )

    st.subheader(f"Delete an Existing {delete_type}")

    if delete_type != "Observation":
        manage_reference_record(delete_type, "delete")

    elif not record_options:
        st.info("No observations available.")

    else:
        selected = st.selectbox(
            "Select Observation",
            list(record_options),
            key="delete_select"
        )

        record = record_options[selected]

        st.dataframe(
            pd.DataFrame([record]),
            hide_index=True
        )

        st.warning(
            "Deleting this observation is permanent."
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this record.",
            key=f"confirm_delete_{record['observation_id']}"
        )

        if st.button(
            "Delete Observation",
            disabled=not confirm
        ):
            try:
                execute_query("""
                    DELETE FROM observation
                    WHERE observation_id = %s
                """, (int(record["observation_id"]),))

                refresh_with_message(
                    "Observation deleted successfully."
                )

            except psycopg2.Error as e:
                st.error(str(e))
