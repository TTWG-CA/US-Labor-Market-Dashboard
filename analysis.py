import pandas as pd
import numpy as np
import plotly.express as px

df = pd.read_csv('bls_data.csv', parse_dates=['date'])
df = df.sort_values(by=['indicator', 'date']).reset_index(drop=True)
# Economic Analysis and Calculations
## Calculations and EDA for Total Nonfarm Payroll Employment 
payroll_data = df[df['indicator']== 'Total Nonfarm Payroll Employment']


payroll_data['mnthly_job_change'] = payroll_data['value'].diff()* 1000 # Displays # of job changes per month

max_change = payroll_data['mnthly_job_change'].max() # Greatest job gain
min_change = payroll_data['mnthly_job_change'].min() # Greatest job loss
mean_change = payroll_data['mnthly_job_change'].mean() #Average job gain
median_change = payroll_data['mnthly_job_change'].median() #Median job gain

date_max_change = payroll_data[payroll_data['mnthly_job_change'] == max_change]
date_max_change = date_max_change['date']
date_max_change # Date that had the largest job gain

date_min_change = payroll_data[payroll_data['mnthly_job_change'] == min_change]
date_min_change = date_min_change['date']
date_min_change # Date that had the largest job loss

fig1 = px.bar(data_frame= payroll_data, x = 'date', y = 'mnthly_job_change')
fig1.update_layout(title = "Job Change", xaxis_title = "Date", yaxis_title = "Monthly Job Change")
payroll_conditions = [payroll_data['mnthly_job_change'] > 0, payroll_data['mnthly_job_change'] < 0]
payroll_choices = ['Green', 'Red']
payroll_data['job_direction'] =np.select(payroll_conditions, payroll_choices, default= 'Grey')
fig1.update_traces(marker_color = payroll_data['job_direction'])

## Calculations and EDA for Unemployment Rate
unemployment_data = df[df['indicator'] == 'Unemployment Rate']

max_unemployment = unemployment_data['value'].max() 
min_unemployment = unemployment_data['value'].min() 
mean_unemployment = unemployment_data['value'].mean() 
median_unemployment = unemployment_data['value'].median()

date_max_unemployment = unemployment_data[unemployment_data['value'] == max_unemployment]
date_max_unemployment = date_max_unemployment['date']

date_min_unemployment = unemployment_data[unemployment_data['value'] == min_unemployment]
date_min_unemployment = date_min_unemployment['date']

fig2 = px.line(data_frame= unemployment_data, x = 'date', y='value')
fig2.update_layout(title = 'Unemployment Rate Over Time', xaxis_title = 'Date', yaxis_title = 'Unemployment Rate (%)')

unemployment_data['unemployment_change'] = unemployment_data['value'].diff()
unemployment_conditions = [unemployment_data['unemployment_change'] > 0, unemployment_data['unemployment_change'] < 0]
unemployment_choices = ['Red', 'Green']
unemployment_data['unemployment_direction'] =np.select(unemployment_conditions, unemployment_choices, default= 'Grey')


fig3 = px.bar(data_frame= unemployment_data, x = 'date', y='unemployment_change')
fig3.update_layout(title = 'Monthly Change in U.S. Unemployment Rate', xaxis_title = 'Date', yaxis_title = 'Change in Unemployment (Percentage Points)')
fig3.update_traces(marker_color = unemployment_data['unemployment_direction'])

## Calculations and EDA for CPI 
cpi_data = df[df['indicator'] == 'Consumer Price Index']
cpi_data['yoy_inflation'] = cpi_data['value'].pct_change(periods = 12, fill_method= None) * 100 # Year-over-year inflation percentage

max_inflation = cpi_data['yoy_inflation'].max() 
min_inflation = cpi_data['yoy_inflation'].min() 
mean_inflation = cpi_data['yoy_inflation'].mean() 
median_inflation = cpi_data['yoy_inflation'].median()

fig4= px.line(data_frame= cpi_data, x = 'date', y ='yoy_inflation')
fig4.update_layout(title = 'U.S. Year-over-Year Inflation', xaxis_title = 'Date', yaxis_title = 'Inflation Rate (%)')
fig4.add_hline(y = 2, line_dash = 'dash', line_color = 'red', line_width = 2, annotation_text = '2% Inflation Benchmark')

## Calculations and EDA for Average Hourly Earnings
average_hourly_earnings = df[df['indicator'] == 'Average Hourly Earnings']

average_hourly_earnings['nominal_wage_growth'] = average_hourly_earnings['value'].pct_change(periods = 12, fill_method= None) * 100

combined = pd.merge(average_hourly_earnings[['date', 'nominal_wage_growth']], cpi_data[['date', 'yoy_inflation']], on = 'date', how = 'inner')
combined['real_wage_growth'] = ((1+ (combined['nominal_wage_growth']/ 100)) / (1+(combined['yoy_inflation']/100)) - 1) *100

fig5 = px.line(data_frame = combined, x = 'date', y = ['nominal_wage_growth', 'yoy_inflation'])
fig5.update_layout(title = 'U.S. Wage Growth vs. Inflation', xaxis_title = 'Date', yaxis_title ='Year-over-Year Change (%)', legend_title_text = 'Economic Indicator')
fig5.update_traces(name='Nominal Wage Growth',selector=dict(name='nominal_wage_growth'))
fig5.update_traces(name='Inflation Rate',selector=dict(name='yoy_inflation'))

real_wage_conditions = [combined['real_wage_growth'] > 0, combined['real_wage_growth'] < 0]
real_wage_choices = ['Green', 'Red']
combined['real_wage_directions'] =np.select(real_wage_conditions, real_wage_choices, default= 'Grey')
fig6 = px.bar(data_frame= combined, x = 'date', y = 'real_wage_growth')
fig6.update_layout(title='U.S. Real Wage Growth',xaxis_title='Date',yaxis_title='Year-over-Year Real Wage Growth (%)')
fig6.update_traces(marker_color = combined['real_wage_directions'])

## Calculation and EDA for Civilian Labor Force, Civilian Employment, Labor Force Participation Rate
labor_force_data = df[df['indicator'] == 'Civilian Labor Force']
civilian_employment_data = df[df['indicator'] == "Civilian Employment"]
participation_data = df[df['indicator'] == "Labor Force Participation Rate"] 

labor_force_data['yoy_labor_force_growth'] = labor_force_data['value'].pct_change(periods = 12, fill_method= None) *100
civilian_employment_data['yoy_employment_growth'] = civilian_employment_data['value'].pct_change(periods = 12, fill_method= None) * 100

combine2 = pd.merge(labor_force_data[['date', 'yoy_labor_force_growth']], civilian_employment_data[['date', 'yoy_employment_growth']], on = 'date', how= 'inner')

fig7 = px.line(data_frame= combine2, x= 'date', y = ['yoy_labor_force_growth', 'yoy_employment_growth'])
fig7.update_layout(title = 'U.S. Labor Force Growth vs. Employment Growth', xaxis_title = 'Date', yaxis_title = 'Year-over-Year Growth (%)', legend_title_text = 'Economic Indicator')
fig7.update_traces(name='Labor Force Growth',selector=dict(name='yoy_labor_force_growth'))
fig7.update_traces(name='Employment Growth',selector=dict(name='yoy_employment_growth')) 

fig8 = px.line(data_frame= participation_data, x = 'date', y='value')
fig8.update_layout(title = 'U.S. Labor Force Participation Rate', xaxis_title='Date', yaxis_title = 'Participation Rate(%)')

participation_data['yoy_participation_change'] =participation_data['value'].diff(periods = 12)
participation_conditions = [participation_data['yoy_participation_change'] > 0, participation_data['yoy_participation_change'] < 0]
participation_choices = ['Green', 'Red']
participation_data['participation_direction'] =np.select(participation_conditions, participation_choices, default= 'Grey')

fig9 = px.bar(data_frame= participation_data, x = 'date', y = 'yoy_participation_change')
fig9.update_layout(title = 'U.S. Year-over-Year Labor Force Participation Change', xaxis_title = 'Date', yaxis_title = '  Change in Participation Rate (Percentage Points)')
fig9.update_traces(marker_color = participation_data['participation_direction'])