
# 🌱 AgriScope — Agricultural Database Management System

**CSE 412: Database Management | Arizona State University | Fall 2026**

**Team 20**

- Anshika Kedia
- Madhumitha Thumati
- Prajakta Punjaji Kadukar
- Sneha Joshi

## Project Overview

AgriScope is an interactive, AI-powered agricultural database management
and analytics application built using Streamlit, PostgreSQL, and Google
Gemini.

The application enables users to explore, analyze, compare, and manage
agricultural data obtained from the Food and Agriculture Organization
of the United Nations (FAOSTAT), covering the years 2018–2024.

Users can interact with the database through interactive dashboards,
filter agricultural records, visualize historical trends, perform
database management operations, and ask natural-language questions
through an integrated AI Assistant.

The AI Assistant translates natural-language questions into validated,
read-only SQL queries and generates responses based on actual
PostgreSQL database results.

## Dataset

| Category | Description |
|----------|-------------|
| Countries | Brazil, China, India, United States of America |
| Crops | Maize (corn), Rice, Soya beans, Wheat |
| Metrics | Production, Yield, Area harvested |
| Time Period | 2018–2024 |
| Total Observations | 336 |
| Data Source | FAOSTAT |
| Database | PostgreSQL |

The initial dataset contains 336 agricultural observations across
four countries, four crops, three agricultural metrics, and seven years.

## Application Features

### 1. Home Dashboard

- Live database statistics
- Total countries, crop varieties, observations, and years covered
- Centralized navigation to all application modules
- Consistent agricultural-themed user interface

### 2. Explore Data

- Filter agricultural records by country, crop, metric, and year
- View agricultural records in interactive data tables
- Visualize historical agricultural trends
- Export filtered data as CSV files

### 3. Analytics

- Compare agricultural performance across countries
- View country rankings and agricultural metric values
- Visualize agricultural trends over time
- Analyze production growth
- Evaluate yield stability and agricultural risk
- Interactive Plotly charts and comparison tables

### 4. Manage Records

- Insert new database records
- Update existing database records
- Delete database records
- Manage countries, crops, and agricultural observations
- Duplicate record prevention
- Foreign key protection
- Deletion confirmation
- Database operation feedback
- Persistent changes stored in PostgreSQL

### 5. AI Assistant — Ask AgriScope

- Google Gemini integration
- Natural-language agricultural questions
- Automatic database schema discovery
- Agricultural metadata lookup
- AI-generated SQL queries
- SQL query validation
- Read-only database transactions
- Natural-language responses based on database results
- View underlying database results
- View generated SQL queries
- Five suggested agricultural questions
- Support for custom questions
- Multiple questions within a chat session
- Clear conversation functionality
- Handling of questions outside the available dataset
- Optional persistent local API key configuration

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Streamlit | Web application interface |
| PostgreSQL | Relational database management |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualization |
| Psycopg2 | Python-to-PostgreSQL connectivity |
| Google Gemini | Natural-language interpretation and response generation |
| Google Gen AI SDK | Gemini API integration |
| SQLGlot | SQL parsing and validation |
| Git and GitHub | Version control and collaboration |

## System Architecture

The application consists of a Streamlit presentation layer,
a Python application layer, and a PostgreSQL database layer.

    User
      |
      v
    Streamlit Web Application
      |
      +-- Home Dashboard
      +-- Explore Data
      +-- Analytics
      +-- Manage Records
      +-- AI Assistant
              |
              v
         AI Agent Module
              |
              +-- Database Schema Discovery
              +-- Metadata Lookup
              +-- Google Gemini API
              +-- SQL Validation
              |
              v
         PostgreSQL Database

The Explore Data, Analytics, and Manage Records modules communicate
with PostgreSQL through the shared database connection module.

The AI Assistant additionally uses Google Gemini to generate SQL
queries and interpret the results returned from PostgreSQL.

## AI Assistant Architecture

The AI Assistant follows a structured natural-language-to-SQL
workflow:

1. The user enters an agricultural question.
2. The application retrieves the database schema.
3. Relevant agricultural metadata is retrieved from PostgreSQL.
4. The question, schema, and metadata are provided to Google Gemini.
5. Gemini generates a SQL query.
6. The generated SQL is parsed and validated using SQLGlot.
7. The validated query is executed in a read-only PostgreSQL transaction.
8. The database results are returned to Gemini.
9. Gemini generates a natural-language response based on the results.
10. The application displays the response, database results, and
    generated SQL.

### AI Agent Functions

| Function | Description |
|----------|-------------|
| `get_database_schema()` | Retrieves the relational database schema |
| `search_metadata()` | Retrieves available countries, crops, metrics, and years |
| `validate_sql()` | Parses and validates generated SQL queries |
| `execute_sql()` | Executes validated queries using read-only transactions |
| `ask_agent()` | Coordinates SQL generation, execution, and response generation |

### AI Query Safety

The AI Assistant includes several safeguards:

- Only validated SELECT queries are permitted.
- Multiple SQL statements are rejected.
- Database modification statements are rejected.
- Queries are restricted to approved database tables.
- SQL functions are restricted through an allowlist.
- Queries execute inside read-only PostgreSQL transactions.
- Database statement execution is subject to a timeout.
- Returned database results are limited to 500 rows.

The AI Assistant is intended for database exploration and does not
provide record-management functionality. Database modifications must
be performed through the Manage Records module.

These safeguards are intended for this academic application and
are not a substitute for a comprehensive production security audit.

## Project Structure

    CSE412-Agricultural-Database/
    ├── .streamlit/
    │   └── config.toml
    ├── pages/
    │   ├── 1_Explore_Data.py
    │   ├── 2_Analytics.py
    │   ├── 3_Manage_Records.py
    │   └── 4_AI_Assistant.py
    ├── sql/
    │   ├── crop_project.sql
    │   ├── crop_data.sql
    │   ├── crop_queries.sql
    │   └── agricultural_db_dump.sql
    ├── .gitignore
    ├── Home.py
    ├── ai_agent.py
    ├── database.py
    ├── requirements.txt
    └── README.md

### Important Files

| File | Description |
|------|-------------|
| `Home.py` | Main application entry point and dashboard |
| `database.py` | Shared PostgreSQL database connection |
| `ai_agent.py` | Gemini integration, SQL validation, and AI query workflow |
| `1_Explore_Data.py` | Agricultural data exploration interface |
| `2_Analytics.py` | Agricultural analytics and visualizations |
| `3_Manage_Records.py` | Database management interface |
| `4_AI_Assistant.py` | Natural-language agricultural query interface |
| `crop_project.sql` | Database schema and constraints |
| `crop_data.sql` | Agricultural dataset insertion statements |
| `crop_queries.sql` | Agricultural SQL queries |
| `agricultural_db_dump.sql` | Database schema and data dump |
| `requirements.txt` | Required Python dependencies |
| `config.toml` | Streamlit application theme configuration |
| `.gitignore` | Excludes local credentials and unnecessary files |

## Installation and Setup

### Prerequisites

Ensure the following are available:

- Python 3.13 recommended (development environment)
- PostgreSQL
- Git
- pip
- A web browser
- Internet access and a Gemini API key for the AI Assistant only

The other application modules do not require a Gemini API key.

### Step 1: Clone the Repository

The repository is private for academic integrity purposes.
Authorized graders must have access to the GitHub repository.

    git clone https://github.com/pkadukar/CSE412-Agricultural-Database.git
    cd CSE412-Agricultural-Database

### Step 2: Create a Virtual Environment

Create a Python virtual environment:

    python3 -m venv .venv

Activate on macOS or Linux:

    source .venv/bin/activate

Activate on Windows Command Prompt:

    .venv\Scripts\activate

Activate on Windows PowerShell:

    .venv\Scripts\Activate.ps1

### Step 3: Install Dependencies

Install all required Python packages:

    pip install -r requirements.txt

Verify the installed dependencies:

    pip check

Expected output:

    No broken requirements found.

### Step 4: Set Up PostgreSQL

Ensure PostgreSQL is installed and running.

For the PostgreSQL configuration used in CSE 412, start the
existing database server using:

    pg_ctl -D ~/db412 -o "-k /tmp -p 8888" start

This command assumes an initialized PostgreSQL data directory
already exists at `~/db412`.

If the server is already running, this command can be skipped.

For graders using a different PostgreSQL installation, start
PostgreSQL using the appropriate commands for that installation
and configure the connection parameters in Step 5.

#### Create the Database

For the CSE 412 PostgreSQL configuration:

    createdb -h /tmp -p 8888 agricultural_db

#### Restore the Database Dump (Recommended)

Restore the provided database dump:

    psql -h /tmp -p 8888 -d agricultural_db -v ON_ERROR_STOP=1 -f sql/agricultural_db_dump.sql

The dump contains the database schema and agricultural records.

Restore the database dump into an empty database only.

#### Alternative Database Initialization

Alternatively, initialize an empty database using the individual
schema and data insertion files:

    psql -h /tmp -p 8888 -d agricultural_db -v ON_ERROR_STOP=1 -f sql/crop_project.sql

    psql -h /tmp -p 8888 -d agricultural_db -v ON_ERROR_STOP=1 -f sql/crop_data.sql

**Important:** Use only one initialization method.

Do not restore the database dump and then execute the schema
and data insertion files against the same database.

### Step 5: Configure the Database Connection

The application uses the following default connection settings:

| Parameter | Default Value |
|-----------|---------------|
| Host | `/tmp` |
| Port | `8888` |
| Database | `agricultural_db` |
| User | Current system username |

The default configuration matches the PostgreSQL environment
used in CSE 412.

For a different PostgreSQL installation, the connection can
be configured using environment variables:

| Environment Variable | Description |
|----------------------|-------------|
| `DB_HOST` | PostgreSQL hostname or Unix socket directory |
| `DB_PORT` | PostgreSQL server port |
| `DB_NAME` | Database name |
| `DB_USER` | PostgreSQL username |
| `PGPASSWORD` | PostgreSQL password, if required |

For example, on macOS or Linux using a standard PostgreSQL
installation:

    export DB_HOST=localhost
    export DB_PORT=5432
    export DB_NAME=agricultural_db
    export DB_USER=your_postgresql_username

For Windows PowerShell:

    $env:DB_HOST = "localhost"
    $env:DB_PORT = "5432"
    $env:DB_NAME = "agricultural_db"
    $env:DB_USER = "your_postgresql_username"

Use the actual hostname, port, username, and authentication
settings for your PostgreSQL installation.

When using an alternative connection configuration, update the
database creation and restoration commands accordingly.

For example:

    createdb -h localhost -p 5432 -U your_postgresql_username agricultural_db

    psql -h localhost -p 5432 -U your_postgresql_username -d agricultural_db -v ON_ERROR_STOP=1 -f sql/agricultural_db_dump.sql

Do not commit database passwords or other credentials to GitHub.

### Step 6: Test the Database Connection

Run:

    python database.py

Expected output for the initial dataset:

    Database connected successfully!
    Total observations: 336

If the connection fails, verify that PostgreSQL is running,
the database has been restored, and the connection settings
match your PostgreSQL installation.

### Step 7: Launch the Application

Run the following command from the root project directory:

    streamlit run Home.py

The application should open automatically in your browser.

The default Streamlit address is:

    http://localhost:8501

If a different port is assigned, use the Local URL displayed
in the terminal.

## Google Gemini API Configuration

The AI Assistant uses Google Gemini to interpret natural-language
questions, generate read-only SQL queries, and provide responses
based on actual PostgreSQL database results.

A valid Gemini API key is required to use this feature.

The API key is intentionally excluded from the GitHub repository
for security purposes.

Graders can configure their own Gemini API key using either
of the following methods.

### Option 1: Enter the API Key in the Application

This is the quickest option for evaluating the AI Assistant.

1. Obtain a Gemini API key from Google AI Studio:

   https://aistudio.google.com/apikey

2. Launch the AgriScope application.
3. Navigate to the AI Assistant page.
4. Locate the AI Configuration section in the sidebar.
5. Enter your Gemini API key in the password-protected input field.
6. Confirm that the "API key configured" message appears.
7. Select a suggested question or enter a custom question.

When using this method, the API key may need to be entered
again after refreshing the browser or restarting the application.

### Option 2: Persistent Local Configuration (Recommended)

To avoid entering the API key every time the application is
refreshed or restarted:

1. Locate the `.streamlit` folder in the project directory.
2. Create a file named `secrets.toml` inside this folder.
3. Add the following configuration:

       GEMINI_API_KEY = "YOUR_ACTUAL_API_KEY"

4. Replace the placeholder with your own Gemini API key.
5. Keep the quotation marks around the API key.
6. Save the file.
7. Restart the Streamlit application.
8. Navigate to the AI Assistant page.

The application should automatically retrieve the API key and
display the "API key configured" message.

The local folder structure will be:

    .streamlit/
    ├── config.toml
    └── secrets.toml

The `secrets.toml` file is excluded from version control through
`.gitignore`.

Never commit this file or expose your API key publicly.

### Option 3: Environment Variable

The API key can also be supplied through the `GEMINI_API_KEY`
environment variable before launching Streamlit.

The application checks for an API key in the following order:

1. Environment variable
2. Streamlit local secrets
3. Manual sidebar input

### Gemini Model Configuration

| Parameter | Value |
|-----------|-------|
| AI Provider | Google Gemini |
| Default Model | `gemini-3.5-flash-lite` |
| API Version | `v1beta` |
| SDK | Google Gen AI SDK |

The default model can be overridden using the `GEMINI_MODEL`
environment variable if necessary.

Gemini model availability and API usage limits may depend on
the API key and Google AI Studio account configuration.

**Important:** The Home, Explore Data, Analytics, and Manage
Records pages do not require a Gemini API key.

## Using the Application

### Home

The homepage provides an overview of the agricultural dataset
and live database statistics.

Use the navigation cards or the sidebar to access the other
application modules.

### Explore Data

1. Navigate to Explore Data.
2. Select the desired countries, crops, agricultural metrics,
   and years.
3. Review the filtered agricultural records.
4. Explore the available visualizations.
5. Export filtered results as a CSV file if needed.

### Analytics

1. Navigate to Analytics.
2. Select a crop variety, agricultural metric, comparison year,
   and countries.
3. Use the available analytics tabs:

   - Compare countries
   - Trends over time
   - Growth and risk

4. Review the interactive charts, rankings, and analytical results.

### Manage Records

1. Navigate to Manage Records.
2. Select the appropriate record category.
3. Choose the desired database operation.
4. Enter or modify the required record information.
5. Confirm the operation.
6. Review the success or error message.

Changes made through this module are stored directly in
PostgreSQL.

For evaluation purposes, temporary test records should be
removed after testing to preserve the original dataset.

### AI Assistant

1. Navigate to AI Assistant.
2. Configure a Gemini API key if one has not already been configured.
3. Select a suggested agricultural question or type a custom question.
4. Submit the question.
5. Review the AI-generated natural-language response.
6. Expand "View Database Results" to inspect the underlying data.
7. Expand "View Generated SQL" to inspect the generated query.
8. Submit additional questions using the chat input.
9. Select "Clear Conversation" to reset the current chat.

The interface retains questions and responses during the current
session. Each question should contain the relevant context needed
to interpret it independently.

## Example AI Assistant Questions

The following five questions correspond to the example scenarios
identified during the project proposal phase.

1. Which country had the highest wheat yield in 2024?

2. Compare maize production in the USA and Brazil from 2018–2024.

3. Which country had the largest increase in rice yield from
   2020 to 2024?

4. Which crop had the highest production in India in 2024?

5. Does the country with the highest production of soybeans
   also have the highest yield?

Additional custom questions can also be entered, such as:

- Which country had the highest production of wheat in 2019?
- What was the area of land harvested for rice in India in 2020?
- What was India's rice production in 2015?

The final example demonstrates handling of questions outside
the available dataset.

## Database Schema

The application uses five relational tables.

| Table | Purpose |
|-------|---------|
| `country` | Stores country information |
| `crop` | Stores agricultural crop information |
| `element` | Stores agricultural metric definitions |
| `data_source` | Stores agricultural data source information |
| `observation` | Stores agricultural measurements |

The `observation` table connects countries, crops, agricultural
metrics, and data sources through foreign keys.

    country      ───┐
                   │
    crop         ───┤
                   ├── observation
    element      ───┤
                   │
    data_source  ───┘

Each agricultural observation contains information about the
country, crop, agricultural metric, data source, year, numerical
value, and measurement unit.

The database schema includes:

- Primary key constraints
- Foreign key constraints
- Unique constraints
- Check constraints
- Referential integrity protection

These constraints help maintain consistency and prevent invalid
or duplicate agricultural records.

## Testing and Validation

The application was tested locally using the restored PostgreSQL
agricultural database.

### Application Testing

The following functionality was tested during development:

- Database connectivity
- Live dashboard statistics
- Agricultural data filtering
- Interactive visualizations
- Database record management
- AI Assistant integration
- Suggested and custom questions
- Multiple consecutive AI questions
- Clear conversation functionality
- Persistent API key configuration
- Out-of-range question handling
- SQL query validation
- Python dependency compatibility

### SQL Validation Tests

The following SQL operations were tested directly against
the AI Assistant's SQL validation function.

| SQL Operation | Expected Result | Test Result |
|---------------|-----------------|-------------|
| SELECT | Allowed | Passed |
| DELETE | Blocked | Passed |
| DROP | Blocked | Passed |
| UPDATE | Blocked | Passed |
| INSERT | Blocked | Passed |
| TRUNCATE | Blocked | Passed |
| Multiple SQL statements | Blocked | Passed |

The validation tests did not execute destructive SQL commands
against the agricultural database.

### AI Response Verification

The following question was independently verified by executing
a separate SQL query directly against PostgreSQL:

"Does the country with the highest production of soybeans
also have the highest yield?"

The verified results for 2024 were:

| Metric | Country | Value |
|--------|---------|-------|
| Highest soybean production | Brazil | 144,473,768 tonnes |
| Highest soybean yield | United States of America | 3,412.50 kg/ha |

The AI Assistant correctly determined that the country with
the highest soybean production did not have the highest
soybean yield.

The returned countries, measurement values, units, and year
matched the independently retrieved PostgreSQL results.

### Out-of-Range Data Test

Question:

"What was India's rice production in 2015?"

The AI Assistant correctly identified that the dataset covers
2018–2024 and that agricultural data for 2015 was unavailable.

### Dependency Verification

The application dependencies were verified using:

    pip check

Result:

    No broken requirements found.

## Troubleshooting

### Database Connection Failed

- Confirm that PostgreSQL is running.
- Verify the hostname and port.
- Confirm that `agricultural_db` exists.
- Verify the PostgreSQL username and authentication settings.
- Ensure the database dump has been restored.
- Run `python database.py` to test the connection independently.

### Database Tables Already Exist

The database may have already been initialized.

Do not execute both database initialization methods against
the same database.

Use the existing correctly initialized database or restore
the dump into a separate empty database.

### ModuleNotFoundError

Ensure the virtual environment is activated and run:

    pip install -r requirements.txt

### Gemini API Key Is Required

Obtain a Gemini API key from Google AI Studio and enter it
through the AI Assistant sidebar or configure it using
`.streamlit/secrets.toml`.

### API Key Does Not Persist

Verify that the local secrets file is located at:

    .streamlit/secrets.toml

Verify that its contents follow valid TOML syntax:

    GEMINI_API_KEY = "YOUR_ACTUAL_API_KEY"

The quotation marks are required.

Save the file and restart Streamlit.

### Gemini API Request Fails

Verify the following:

- The API key is valid.
- Internet access is available.
- The configured Gemini model is available to the API key.
- The Google Gemini API usage quota has not been exceeded.
- The required Google Gen AI SDK is installed.

The remaining application modules can still be used if the
Gemini API is temporarily unavailable.

### Streamlit Port Is Already in Use

Use the Local URL displayed in the terminal or specify a
different available port:

    streamlit run Home.py --server.port 8502

## Current Scope and Limitations

- The initial agricultural dataset covers four countries,
  four crop varieties, and three agricultural metrics.
- The initial dataset covers the years 2018–2024.
- The AI Assistant requires a valid Gemini API key and
  internet access.
- AI-generated SQL and response wording may vary between
  requests.
- Users can inspect the generated SQL and database results
  to verify AI-generated answers.
- The AI Assistant executes read-only queries.
- Individual questions are processed independently, although
  conversation history is displayed during the session.
- The application is designed for local execution and
  academic demonstration.

## Security and Credential Management

The following files are excluded from version control:

- `.streamlit/secrets.toml`
- `.env`

Gemini API keys and database credentials should never be
committed to GitHub.

The repository is maintained privately for academic integrity
purposes and is intended to be accessed by authorized team
members, instructors, and graders.

## Data Source

**FAOSTAT — Food and Agriculture Organization of the United Nations**

Crops and Livestock Products Database:

https://www.fao.org/faostat/en/#data/QCL

Agricultural records were obtained from FAOSTAT and organized
into a relational PostgreSQL database for exploration, analysis,
and academic demonstration.

## Academic Purpose

AgriScope was developed as part of the CSE 412 Database
Management course at Arizona State University.

The project demonstrates the practical application of:

- Relational database design
- Database schema implementation
- SQL query development
- Database integrity constraints
- Database connectivity
- CRUD operations
- Data visualization and analytics
- Natural-language-to-SQL integration
- AI-assisted database exploration

**Arizona State University | CSE 412 | Team 20 | Fall 2026**
