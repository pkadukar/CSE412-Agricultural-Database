CSE412 Database Management, Arizona State University 
By: Anshika Kedia, Madhumitha Thumati, Prajakta Punjaji Kadukar, Sneha Joshi
What is AgriScope?
AgriScope is a website application designed for exploration and management of agricultural data provided by the FAOSTAT service of the Food and Agriculture Organization of the United Nations. This database includes data for four countries (Brazil, China, India, United States) four crops (maize, rice, soya beans, wheat) and three indicators (area planted, yield, production) from 2018 to 2024. There are 336 records in this database.
This application contains four screens:
Screen
Use
Home
See live database totals and jump to any other screen
Explore Data
Filter the records, view trend charts and download results
Analytics
Compare countries, follow trends, and find growth and risk patterns
Manage Data
Add, change or delete records in the database


Start the application by 
Before you begin: PostgreSQL must be running and the AgriScope database must be loaded (see the project README for setup).
Open a terminal in the project folder.
Activate the virtual environment: source .venv/bin/activate (macOS or Linux) or .venv\Scripts\activate(Windows).
Create and activate a virtual environment (skip creating it if .venv already exists):
Run
python3 -m venv .venv
source .venv/bin/activate
Install ‘ pip install -r requirements.txt’
Set your database settings again in this same window (they reset with each new Terminal window):
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=crop_project
export DB_USER=postgres
export PGPASSWORD='choose_a_password'
Use your own password.
Test the connection, then start the app:   
python database.py
Start the app: streamlit run Home.py.
Your browser opens at http://localhost:8502. If it does not, open that address manually
To stop the app, return to the terminal and press Ctrl+C.

Home
The Home screen is the starting point.
The Dataset shows live counts read from the database: countries, crop varieties, observations and years covered. 
If you add or delete records, these numbers change the next time the page loads.
The three cards under Explore the platform open the other screens. Click the link at the bottom of a card, or use the page list in the left sidebar.



Explore Data
Look at the raw records for any combination of country, crop, measure and years.
Filtering
The filters are in the left sidebar under Data Filters.
Countries: pick one or more countries. All four are selected at first. Click the small x on a name to remove it.
Crop Varieties: pick one or more crops.
Agricultural Metric: choose one measure at a time: Production (tonnes), Yield (kilograms per hectare) or Area harvested (hectares). The default is Production.
Year Range: drag the two ends of the slider to choose the first and last year.
The page updates immediately when you change a filter

Reading the results
The four summary cards at the top show how many records match, how many countries and crops are included, and the metric chosen.
Agricultural Trends is a line chart with one line for each country and crop pair. 
Hover over a point to see its value. Click an entry in the legend to hide or show a line.
Agricultural Records is a table of the matching rows with country, crop, metric, year, value and unit.


You can download Datasets as a CSV under the table to save the rows. 

4. Analytics
Calculations done inside the database. Its filters are in the left sidebar under Analytics Filters:
Crop Variety
Agricultural Metric
Comparison Year 
Countries

Tab 1: Compare countries
Shows how the countries rank for the chosen crop, metric and year.
Three cards show the top country, its value, and how many countries were compared.
The bar chart shows each country's value. 
The donut chart shows each country's share of the total. 
Share appears only for Production and Area harvested, because a share of yield has no meaning.
The table lists rank, country, value, unit and share in percent.

Tab 2: Trends over time
Shows how the chosen metric changed from 2018 to 2024.
One line per country.
Year-over-year change (%) which shows grouped bars showing how much each country's value increased or decreased compared with the previous year. 
The first year has no bar because there is no earlier year to compare with.
Combined total is an area chart adding the selected countries together (Production and Area harvested only).

Tab 3: Growth and risk
This tab covers all crops, not only the one chosen in the sidebar. It only shows the selected metric and countries.
Average yearly growth is the typical percent change per year between 2018 and 2024 for every country and crop.
Yield stability is how much yearly yields vary compared with their average. A lower percentage means steadier yields.
Large year-over-year drops will use the slider to choose how big a fall to look for (5% to 30%). The table lists each country, crop and year where the value fell by more than that. A green message appears if there are none.


5. Manage Records
This screen is used to change what is stored in the database. Changes here are permanent.
Insert
Open Manage Records and choose the add or insert option.
Pick the country, crop and metric, then enter the year and the value.
Click the save button and check confirmation message.
Update
Choose the update option and find the record by country, crop, metric and year.
Enter the new value or note.
Click save and check the confirmation message.
Delete
Choose the delete option and select the record.
Tick the confirmation box. Users are notified that deleting is permanent.
Click delete and check confirmation message.

Rules the database enforces

6. Troubleshooting

7. About the data

	Source
	Measures units ect 
8. Contribution
