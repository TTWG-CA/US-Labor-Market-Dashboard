# Importing streamlit and creating dashboard
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import importlib
import analysis
importlib.reload(analysis)

st.set_page_config(page_title= "U.S. Labor Market Dashboard", layout= "wide")
st.title("U.S. Labor Market Dashboard")
st.header("Economic Overview")
st.write("This dashboard analyzes economic indicators using data from the U.S. Bureau of Labor Statistics.")

# Display 9 Graphs into 3 different sections
col1, col2, col3 = st.columns(3)

with col1:
    latest_payroll = analysis.payroll_data['value'].iloc[-1] * 1000
    latest_job_change = analysis.payroll_data['mnthly_job_change'].iloc[-1]

    st.metric(label="Total Nonfarm Payroll Employment",value=f"{latest_payroll:,.0f}",delta=f"{latest_job_change:,.0f}")
    st.caption(analysis.payroll_data['date'].iloc[-1].strftime("%B %Y"))

with col2:
    latest_unemployment = analysis.unemployment_data['value'].iloc[-1]
    latest_unemployment_change = analysis.unemployment_data['unemployment_change'].iloc[-1]

    st.metric(label="Unemployment Rate",value=f"{latest_unemployment:.1f}%",delta=f"{latest_unemployment_change:.1f} pp",delta_color="inverse")
    st.caption(analysis.unemployment_data['date'].iloc[-1].strftime("%B %Y"))

with col3:
    latest_inflation = analysis.cpi_data.dropna(subset=['yoy_inflation']).iloc[-1]

    st.metric(label="Year-over-Year Inflation",value=f"{latest_inflation['yoy_inflation']:.2f}%")
    st.caption(latest_inflation['date'].strftime("%B %Y"))


# Second row of metrics
col4, col5, col6 = st.columns(3)

with col4:
    latest_nominal_wage = analysis.average_hourly_earnings.dropna(subset=['nominal_wage_growth']).iloc[-1]

    st.metric(label="Nominal Wage Growth",value=f"{latest_nominal_wage['nominal_wage_growth']:.2f}%")
    st.caption(latest_nominal_wage['date'].strftime("%B %Y"))

with col5:
    latest_real_wage = analysis.combined.dropna(subset=['real_wage_growth']).iloc[-1]

    st.metric(label="Real Wage Growth",value=f"{latest_real_wage['real_wage_growth']:.2f}%")
    st.caption(latest_real_wage['date'].strftime("%B %Y"))

with col6:
    latest_participation = analysis.participation_data.dropna(subset=['value']).iloc[-1]

    st.metric(label="Labor Force Participation Rate",value=f"{latest_participation['value']:.1f}%")
    st.caption(latest_participation['date'].strftime("%B %Y"))


st.divider()


st.sidebar.header("Dashboard Filters")

time_period = st.sidebar.radio("Select Time Period",["1 Year", "3 Years", "5 Years", "All Data"],index=3
                               )
latest_date = analysis.df['date'].max()

if time_period == "1 Year":
    start_date = latest_date - pd.DateOffset(years=1)
elif time_period == "3 Years":
    start_date = latest_date - pd.DateOffset(years=3)
elif time_period == "5 Years":
    start_date = latest_date - pd.DateOffset(years=5)
else:
    start_date = analysis.df['date'].min()

st.sidebar.write(start_date)
st.sidebar.write(latest_date)

def filter_chart(fig):
    filtered_fig = go.Figure(fig)

    for trace in filtered_fig.data:
        trace_data = pd.DataFrame({
            'date': trace.x,
            'value': trace.y
        })

        mask = ((trace_data['date'] >= start_date) &(trace_data['date'] <= latest_date))

        trace.x = trace_data.loc[mask, 'date']
        trace.y = trace_data.loc[mask, 'value']

        if trace.type == 'bar':
            if isinstance(trace.marker.color, (list, tuple, np.ndarray)):
                trace.marker.color = np.array(trace.marker.color)[mask.to_numpy()]

    filtered_fig.update_xaxes(autorange=True)
    filtered_fig.update_yaxes(autorange=True)

    return filtered_fig

# Economic Indicator Tabs

tab1, tab2, tab3 = st.tabs(["Employment","Wages & Inflation","Labor Force"])

with tab1:
    st.header("Employment and Unemployment")
    st.plotly_chart(filter_chart(analysis.fig1))
    st.plotly_chart(filter_chart(analysis.fig2))
    st.plotly_chart(filter_chart(analysis.fig3))

with tab2:
    st.header("Wages and Inflation")
    st.plotly_chart(filter_chart(analysis.fig4))
    st.plotly_chart(filter_chart(analysis.fig5))
    st.plotly_chart(filter_chart(analysis.fig6))

with tab3:
    st.header("Labor Force and Participation")
    st.plotly_chart(filter_chart(analysis.fig7))
    st.plotly_chart(filter_chart(analysis.fig8))
    st.plotly_chart(filter_chart(analysis.fig9))