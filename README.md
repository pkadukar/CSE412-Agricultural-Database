
# 🌱 AgriScope — Agricultural Database Management System

CSE 412: Database Management | Arizona State University

## Project Overview

AgriScope is an interactive agricultural database management
application built using Streamlit and PostgreSQL. It enables
users to explore, analyze, and manage agricultural data
from FAOSTAT covering 2018–2024.

## Dataset

- Countries: Brazil, China, India, United States
- Crops: Maize, Rice, Soya beans, Wheat
- Metrics: Production, Yield, Area harvested
- Observations: 336
- Data Source: FAOSTAT

## Application Features

- Interactive dashboard with live database statistics
- Agricultural data filtering
- Interactive trend visualizations
- CSV data export
- Agricultural analytics
- Insert, update, and delete database records
- Duplicate record prevention
- Foreign key protection
- Deletion confirmation
- Detailed operation feedback

## Technologies Used

- Python
- Streamlit
- PostgreSQL
- Pandas
- Plotly
- Psycopg2
- Git and GitHub

## Project Structure

    CSE412-Agricultural-Database/
    ├── .streamlit/
    │   └── config.toml
    ├── pages/
    │   ├── 1_Explore_Data.py
    │   ├── 2_Analytics.py
    │   └── 3_Manage_Records.py
    ├── sql/
    │   ├── crop_project.sql
    │   ├── crop_data.sql
    │   ├── crop_queries.sql
    │   └── agricultural_db_dump.sql
    ├── Home.py
    ├── database.py
    ├── requirements.txt
    └── README.md

## Installation and Setup

### 1. Clone the repository

    git clone https://github.com/pkadukar/CSE412-Agricultural-Database.git
    cd CSE412-Agricultural-Database

### 2. Create a virtual environment

    python3 -m venv .venv

Activate on macOS or Linux:

    source .venv/bin/activate

Activate on Windows:

    .venv\Scripts\activate

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Set up PostgreSQL

Ensure PostgreSQL is installed and running.

For the CSE 412 PostgreSQL configuration:

    pg_ctl -D ~/db412 -o "-k /tmp -p 8888" start

Create a new database:

    createdb -h /tmp -p 8888 agricultural_db

Restore the database dump:

    psql -h /tmp -p 8888 -d agricultural_db -v ON_ERROR_STOP=1 -f sql/agricultural_db_dump.sql

Restore the dump into an empty database only.

Alternatively, initialize an empty database using
crop_project.sql followed by crop_data.sql.
Do not use both initialization methods.

### 5. Database Configuration

The default connection settings are:

| Parameter | Value |
|-----------|-------|
| Host | /tmp |
| Port | 8888 |
| Database | agricultural_db |
| User | Current system username |

For other PostgreSQL configurations, set the
DB_HOST, DB_PORT, DB_NAME and DB_USER environment
variables accordingly.

Local authentication settings may also require
a PostgreSQL password.

### 6. Test the database connection

    python database.py

Expected output:

    Database connected successfully!
    Total observations: 336

### 7. Launch the application

    streamlit run Home.py

Open http://localhost:8501 in your browser.

## Database Schema

The application uses five relational tables:

- country
- crop
- element
- data_source
- observation

The schema includes primary keys, foreign keys,
unique constraints, and check constraints to
maintain data integrity.

## Data Source

FAOSTAT — Food and Agriculture Organization
of the United Nations

https://www.fao.org/faostat/en/#data/QCL

## Academic Purpose

Developed as part of the CSE 412 Database Management
course at Arizona State University.

