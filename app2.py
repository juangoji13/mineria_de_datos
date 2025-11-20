# app.py - Streamlit dashboard for University Student Data
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(page_title="University Admissions & Retention Dashboard", layout="wide")

st.title("University Admissions, Retention & Satisfaction Dashboard")
st.markdown("Interactive dashboard showing trends in retention, satisfaction and Term comparisons.")

@st.cache_data
def load_data(path="university_student_data.csv"):
    df = pd.read_csv(path)
    # Transformar los departamentos en filas "Department" y "enrolled"
    department_cols = ['Engineering Enrolled', 'Business Enrolled', 'Arts Enrolled', 'Science Enrolled']
    df_long = pd.melt(
        df,
        id_vars=['Year', 'Term', 'Applications', 'Admitted', 'Retention Rate (%)', 'Student Satisfaction (%)'],
        value_vars=department_cols,
        var_name='Department',
        value_name='enrolled'
    )
    # Renombrar para facilitar KPIs y gráficos
    df_long = df_long.rename(columns={
        'Applications':'applications',
        'Admitted':'admitted',
        'Retention Rate (%)':'retention_rate',
        'Student Satisfaction (%)':'satisfaction_score'
    })
    return df_long

df = load_data("university_student_data.csv")

# Sidebar Filters
st.sidebar.header("Filters")
Years = sorted(df['Year'].dropna().unique().astype(int).tolist())
Departments = sorted(df['Department'].dropna().unique().tolist())
Terms = sorted(df['Term'].dropna().unique().tolist())

sel_Years = st.sidebar.multiselect("Year", options=Years, default=Years)
sel_Depts = st.sidebar.multiselect("Department", options=Departments, default=Departments)
sel_Terms = st.sidebar.multiselect("Term", options=Terms, default=Terms)

# Filtrar datos
mask = df['Year'].isin(sel_Years) & df['Department'].isin(sel_Depts) & df['Term'].isin(sel_Terms)
dff = df[mask].copy()

# KPI cards
col1, col2, col3, col4 = st.columns(4)
total_apps = int(dff['applications'].sum())
total_enrolled = int(dff['enrolled'].sum())
avg_retention = dff['retention_rate'].mean()
avg_satisfaction = dff['satisfaction_score'].mean()

col1.metric("Total applications", f"{total_apps:,}")
col2.metric("Total enrolled", f"{total_enrolled:,}")
col3.metric("Avg. retention rate", f"{avg_retention:.2f}" if not np.isnan(avg_retention) else "N/A")
col4.metric("Avg. satisfaction", f"{avg_satisfaction:.2f}" if not np.isnan(avg_satisfaction) else "N/A")

# Retention Rate Trends Over Time
st.subheader("Retention Rate Trends Over Time")
trend = dff.groupby('Year').agg({'retention_rate':'mean'}).reset_index()
fig1 = px.line(trend, x='Year', y='retention_rate', markers=True, labels={'retention_rate':'Retention Rate','Year':'Year'})
st.plotly_chart(fig1, use_container_width=True)

# Satisfaction by Year - bar chart
st.subheader("Student Satisfaction Scores by Year")
sat = dff.groupby('Year').agg({'satisfaction_score':'mean'}).reset_index()
fig2 = px.bar(sat, x='Year', y='satisfaction_score', labels={'satisfaction_score':'Avg Satisfaction','Year':'Year'})
st.plotly_chart(fig2, use_container_width=True)

# Comparison Spring vs Fall
st.subheader("Comparison: Spring vs Fall Terms")
comp = dff.groupby(['Year','Term']).agg({'enrolled':'sum','applications':'sum'}).reset_index()
fig3 = px.bar(comp, x='Year', y=['applications','enrolled'], barmode='group', labels={'value':'Count','Year':'Year'})
st.plotly_chart(fig3, use_container_width=True)

# Department breakdown - pie/donut
st.subheader("Department Enrollment Share (selected filters)")
if 'Department' in dff.columns and 'enrolled' in dff.columns:
    dept = dff.groupby('Department').agg({'enrolled':'sum'}).reset_index()
    fig4 = px.pie(dept, names='Department', values='enrolled', hole=0.4)
    st.plotly_chart(fig4, use_container_width=True)
else:
    st.info("Columns 'Department' and/or 'enrolled' not found to make department breakdown.")


# Mostrar datos filtrados
st.subheader("Sample of filtered data")
st.dataframe(dff.head(100))

st.markdown("---")
st.markdown("**Notes & How to use**: Upload `university_student_data.csv` to the same repo. Use the sidebar to filter by Year, Department and Term. Customize column names mapping if necessary.")
