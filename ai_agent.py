
import os
import json
import pandas as pd
import sqlglot

from sqlglot import exp
from contextlib import closing
from google import genai
from google.genai import types
from database import get_connection


# Gemini configuration
MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

ALLOWED_TABLES = {
    "country",
    "crop",
    "element",
    "data_source",
    "observation"
}


# TOOL 1: Database schema discovery
def get_database_schema():

    query = """
        SELECT
            table_name,
            column_name,
            data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        AND table_name IN (
            'country',
            'crop',
            'element',
            'data_source',
            'observation'
        )
        ORDER BY table_name, ordinal_position;
    """

    with closing(get_connection()) as conn:
        conn.set_session(readonly=True)

        with conn.cursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()

    schema = {}

    for table, column, data_type in rows:

        if table not in schema:
            schema[table] = []

        schema[table].append({
            "column": column,
            "type": data_type
        })

    return {
        "tables": schema,
        "primary_keys": {
            "country": "country_id",
            "crop": "crop_id",
            "element": "element_id",
            "data_source": "source_id",
            "observation": "observation_id"
        },
        "relationships": [
            "observation.country_id = country.country_id",
            "observation.crop_id = crop.crop_id",
            "observation.element_id = element.element_id",
            "observation.source_id = data_source.source_id"
        ]
    }


# TOOL 2: Metadata lookup
def search_metadata():

    metadata = {}

    queries = {
        "countries": """
            SELECT country_id, country_name
            FROM country
            ORDER BY country_name
        """,

        "crops": """
            SELECT crop_id, crop_name
            FROM crop
            ORDER BY crop_name
        """,

        "metrics": """
            SELECT element_id, element_name
            FROM element
            ORDER BY element_name
        """,

        "years": """
            SELECT DISTINCT year
            FROM observation
            ORDER BY year
        """
    }

    with closing(get_connection()) as conn:
        conn.set_session(readonly=True)

        with conn.cursor() as cursor:

            for name, query in queries.items():

                cursor.execute(query)

                columns = [
                    col[0]
                    for col in cursor.description
                ]

                metadata[name] = [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]

    return metadata


# SQL validation
def validate_sql(query):

    statements = sqlglot.parse(
        query,
        read="postgres"
    )

    statements = [
        statement
        for statement in statements
        if statement is not None
    ]

    if len(statements) != 1:
        raise ValueError(
            "Only one SQL statement is allowed."
        )

    statement = statements[0]

    if not isinstance(statement, exp.Select):
        raise ValueError(
            "Only read-only SELECT queries are allowed."
        )

    forbidden = {
        "insert", "update", "delete", "drop",
        "alter", "create", "truncate", "merge",
        "command", "copy", "into", "lock",
        "transaction"
    }

    for node in statement.walk():

        if node.key.lower() in forbidden:
            raise ValueError(
                "The query contains a prohibited operation."
            )

    cte_names = {
        cte.alias_or_name.lower()
        for cte in statement.find_all(exp.CTE)
    }

    for table in statement.find_all(exp.Table):

        if table.name.lower() not in (
            ALLOWED_TABLES | cte_names
        ):
            raise ValueError(
                "The query references an unauthorized table."
            )

        if table.catalog or (
            table.db and table.db.lower() != "public"
        ):
            raise ValueError(
                "Unauthorized database schema."
            )

    # Restrict functions to common analytical operations.
    allowed_functions = {
        "COUNT", "SUM", "AVG", "MIN", "MAX",
        "ROUND", "ABS", "COALESCE", "NULLIF",
        "RANK", "DENSE_RANK", "ROW_NUMBER",
        "LAG", "LEAD", "LOWER", "UPPER",
        "CAST", "CASE", "IF", "STDDEV",
        "STDDEV_POP", "STDDEV_SAMP",
        "VARIANCE", "VAR_POP", "VAR_SAMP",
        "POWER", "SQRT", "TRIM",
        "GREATEST", "LEAST", "EXTRACT",
        "AND", "OR", "NOT", "BETWEEN",
        "IN", "EXISTS", "LIKE", "ILIKE"
    }

    for function in statement.find_all(exp.Func):

        if isinstance(function, exp.Anonymous):
            name = function.name.upper()
        else:
            name = function.sql_name().upper()

        if name not in allowed_functions:
            raise ValueError(
                f"Unsupported SQL function: {name}"
            )

    return statement.sql(dialect="postgres")


# TOOL 3: Execute read-only SQL
def execute_sql(query):

    safe_query = validate_sql(query)

    with closing(get_connection()) as conn:

        # PostgreSQL enforces read-only access
        # for this transaction.
        conn.set_session(readonly=True)

        with conn.cursor() as cursor:

            cursor.execute(
                "SET LOCAL statement_timeout = '5s'"
            )

            cursor.execute(
                "SET LOCAL search_path = pg_catalog, public"
            )

            cursor.execute(safe_query)

            columns = [
                col[0]
                for col in cursor.description
            ]

            rows = cursor.fetchmany(501)

    if len(rows) > 500:
        raise ValueError(
            "Too many results. Please narrow your question."
        )

    return pd.DataFrame(rows, columns=columns)


# Main Gemini agent
def ask_agent(question, api_key=None):

    api_key = api_key or os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key has not been configured."
        )

    if not question.strip():
        raise ValueError("Please enter a question.")

    client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        api_version="v1beta"
    )
)
    schema = get_database_schema()
    metadata = search_metadata()

    # Step 1: Interpret the question
    # and generate PostgreSQL SQL.
    sql_prompt = f"""
You are the SQL agent for AgriScope, an agricultural
database analysis application.

Your responsibility is to answer agricultural
questions using the PostgreSQL database.

DATABASE SCHEMA:
{json.dumps(schema, indent=2)}

AVAILABLE METADATA:
{json.dumps(metadata, indent=2)}

RULES:
1. Generate exactly one PostgreSQL SELECT query.
2. Never generate INSERT, UPDATE, DELETE,
   DROP, ALTER or other modifying commands.
3. Use the exact table and column names provided.
4. Use the canonical names in the metadata.
5. Corn means Maize (corn).
6. Soybeans means Soya beans.
7. USA means United States of America.
8. Production is measured in tonnes.
9. Yield is measured in kilograms per hectare.
10. Area harvested is measured in hectares.
11. Use JOIN, GROUP BY, ORDER BY, aggregation
    and ranking whenever appropriate.
12. Never invent agricultural statistics.
13. Use numeric calculations for comparisons.
14. Do not sum yields across countries or crops.
15. Use only the five agricultural database tables.
16. Do not answer questions outside the dataset.
17. If the request is unsupported or ambiguous,
    return an empty sql value and explain why.
18. When identifying the highest or lowest value,
    include the actual numerical value and unit
    in the SELECT results.
19. Include relevant country, crop, metric and
    year information in the results.
20. When no year is specified for a ranking,
    use the latest available year and state it.

Return a JSON object with exactly two fields:
- sql: the SQL query as a string
- explanation: a short explanation of the operation
- For ranking questions, always return the relevant country
  or crop name, numerical value, unit, and year.

- For comparison questions, return the underlying values
  for each entity being compared.

- For yes/no questions involving agricultural comparisons,
  do not return only a Boolean value. Include the supporting
  country or crop names, numerical values, units, and year.

- If no year is specified for a ranking or comparison,
  use the latest available year and include it in the result.

- Preserve the measurement units stored in the database.

USER QUESTION:
{question}
"""

    sql_response = client.models.generate_content(
        model=MODEL,
        contents=sql_prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0
        )
    )

    generated = json.loads(sql_response.text)

    query = generated.get("sql", "").strip()

    if not query:

        return {
            "answer": generated.get(
                "explanation",
                "This question cannot be answered "
                "using the available dataset."
            ),
            "sql": "",
            "data": pd.DataFrame()
        }

    # Step 2: Validate SQL and retrieve real data.
    results = execute_sql(query)

    if results.empty:

        return {
            "answer": (
                "No matching records were found "
                "in the agricultural database."
            ),
            "sql": query,
            "data": results
        }

    # Step 3: Explain the database results
    # using natural language.
    results_json = results.to_json(
        orient="records",
        default_handler=str
    )

    answer_prompt = f"""
You are AgriScope's agricultural data assistant.

Answer the user's question using ONLY the
database results provided below.

Do not invent statistics or additional facts.
Include the relevant countries, crops, years,
values and units when available.
Explain comparisons clearly.
Keep the response concise and understandable.
If the result cannot fully answer the question,
explain that limitation.

USER QUESTION:
{question}

EXECUTED SQL:
{query}

POSTGRESQL RESULTS:
{results_json}
"""

    try:

        answer_response = client.models.generate_content(
            model=MODEL,
            contents=answer_prompt,
            config=types.GenerateContentConfig(
                temperature=0
            )
        )

        answer = answer_response.text

    except Exception:

        answer = (
            "The database query was successful. "
            "The results are displayed below, but "
            "the AI explanation is currently unavailable."
        )

    return {
        "answer": answer,
        "sql": query,
        "data": results
    }


# Test database tools independently
# without requiring a Gemini API key.
if __name__ == "__main__":

    print("Testing schema discovery...")
    print(json.dumps(
        get_database_schema(),
        indent=2
    ))

    print("\nTesting metadata lookup...")
    print(json.dumps(
        search_metadata(),
        indent=2
    ))

    print("\nTesting read-only SQL execution...")

    result = execute_sql("""
        SELECT COUNT(*) AS total_observations
        FROM observation
    """)

    print(result.to_string(index=False))

    print("\nTesting SQL safety...")

    try:
        validate_sql("DELETE FROM observation")

    except ValueError as error:
        print("Unsafe query blocked:", error)

    print("\nDatabase tools tested successfully!")
