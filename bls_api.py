# Starting the project by grabbing data via API 
import requests
import json 
import pandas as pd
import numpy as np
from datetime import datetime

url = "https://api.bls.gov/publicAPI/v1/timeseries/data/"

# API documentation (seriesid is the economic indicator)
headers = {'Content-type': 'application/json'}
current_year = datetime.now().year
previous_year = current_year - 1

data = json.dumps({"seriesid": ['CES0000000001','LNS14000000', 'LNS11000000', 'LNS12000000', 'CES0500000003', 'CUUR0000SA0', 'LNS11300000'],"startyear":str(previous_year),"endyear": str(current_year)})

p = requests.post(url, data=data, headers=headers, timeout= 30)
p.raise_for_status()

json_data = json.loads(p.text)
if json_data['status'] != 'REQUEST_SUCCEEDED':
    raise ValueError(json_data['message'])

# Exploring json results
data = json_data['Results']

# Creating dictionary of seriesID and assocaited indicator
series_name = {'CES0000000001':"Total Nonfarm Payroll Employment",'LNS14000000':"Unemployment Rate", 'LNS11000000':"Civilian Labor Force", 'LNS12000000':"Civilian Employment", 'CES0500000003':"Average Hourly Earnings", 'CUUR0000SA0':"Consumer Price Index", 'LNS11300000':"Labor Force Participation Rate"}

# Flattening nested layers
pd_data = []
for i in data['series']:
    for j in i['data']:
        j['seriesID'] = i['seriesID']
        pd_data.append(j)      

# Converting dictionary data into pandas DataFrame
df = pd.DataFrame(pd_data)
df.head()
df = df.drop(columns = ['footnotes','latest'], errors= 'ignore')

# Converting Data Types
df['year'] = df['year'].astype(int)
df['value'] = df['value'].replace('-', np.nan)
df['value'] = df['value'].astype(float)

month = df['period'].str.replace('M', '')
year = df['year'].astype(str)

# String concatentation
df['date'] = year + '-' + month

# Converting string to datetime
df['date']= pd.to_datetime(df['date'])

# Adding series_name to dataframe
df['indicator'] = df['seriesID'].map(series_name)

# Validate API data
if df['seriesID'].nunique() != 7:
    raise ValueError("Not all seven economic indicators were collected.")

# Load existing historical data
existing_data = pd.read_csv('bls_data.csv', parse_dates=['date'])

# Combine existing and incoming data
df = pd.concat([existing_data, df], ignore_index=True)

# Identify non-missing values
df['has_value'] = df['value'].notna()

df = df.sort_values(by='has_value', kind='stable')

# Remove duplicate observations
df = df.drop_duplicates(subset=['seriesID', 'date'], keep='last')

# Remove temporary column
df = df.drop(columns=['has_value'])

# Sort chronologically
df = df.sort_values(by=['indicator', 'date']).reset_index(drop=True)

# Export updated data
df.to_csv('bls_data.csv', index=False)

