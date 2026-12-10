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
| bls_api.py | Collects, cleans, and updates BLS economic
