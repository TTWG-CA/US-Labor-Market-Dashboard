# U.S. Labor Market Dashboard

## Project Overview

This project was developed for ECON 8320 – Tools for Data Analysis at the University of Nebraska at Omaha. The purpose of this project is to create an interactive dashboard that monitors the United States labor market using data collected from the U.S. Bureau of Labor Statistics (BLS) Public API.

The dashboard allows users to explore historical economic trends, compare economic indicators, and monitor recently released labor statistics.

## Economic Indicators

The dashboard incorporates seven economic indicators:

- Total Nonfarm Payroll Employment
- Unemployment Rate
- Civilian Labor Force
- Civilian Employment
- Average Hourly Earnings
- Consumer Price Index (CPI)
- Labor Force Participation Rate

Additional calculations include monthly job changes, year-over-year inflation, nominal wage growth, real wage growth, and changes in labor force participation.

## Dashboard Features

- Six dynamically calculated economic metric cards
- Nine interactive Plotly visualizations
- Three economic analysis tabs
- Interactive date range filters
- Dynamic graph scaling
- Historical economic data beginning in January 2017
- Automated data collection through GitHub Actions

## Automated Data Collection

GitHub Actions is configured to collect economic data on the first three Fridays of each month.

The collection script retrieves recent data from the BLS Public API, processes incoming observations, incorporates revisions, removes duplicate observations, and updates the historical CSV dataset.

The dashboard reads the stored CSV file rather than requesting data from the API each time the application loads.

## Project Structure

| File | Description |
|---|---|
| bls_api.py | Collects, cleans, and updates BLS economic data |
| analysis.py | Performs economic calculations and creates visualizations |
| dashboard.py | Creates the interactive Streamlit dashboard |
| bls_data.csv | Stores historical economic observations |
| requirements.txt | Lists required Python libraries |
| .github/workflows/update_data.yml | Defines the automated data collection workflow |

## Technologies Used

- Python
- Pandas
- NumPy
- Requests
- Plotly
- Streamlit
- GitHub Actions
- BLS Public API

## Running the Dashboard Locally

Install the required Python libraries:

`pip install -r requirements.txt`

Launch the Streamlit dashboard:

`python -m streamlit run dashboard.py`

To manually update the stored economic data:

`python bls_api.py`

## Limitations

- Economic indicators have different release schedules.
- Missing observations can affect calculated growth rates.
- Previously reported economic statistics may be revised.
- The automated collection schedule checks for new releases rather than guaranteeing collection on their exact release dates.
- Future automatic updates to the deployed dashboard still require end-to-end verification.

## Live Dashboard

(https://us-labor-market-dashboard-0.streamlit.app/)

## Data Source

U.S. Bureau of Labor Statistics

https://www.bls.gov/

https://www.bls.gov/developers/
