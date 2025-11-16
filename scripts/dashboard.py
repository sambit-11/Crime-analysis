import streamlit as st
import pandas as pd
import plotly.express as px

# ✅ File path
file_path = r"E:\Projects\Data analyst\Crime analysis Project\data\crime_data_cleaned.csv"

# ✅ Load dataset
df = pd.read_csv(file_path)

# ✅ Detect and convert date column automatically
date_col = None
for col in df.columns:
    if 'date' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce')
        date_col = col
        break

st.set_page_config(page_title="Crime Analysis Dashboard", layout="wide")

# ---------------------------------------------------------
# 🔹 Sidebar Filters
# ---------------------------------------------------------
st.sidebar.title("🔍 Filter Crime Data")
if date_col:
    start_date, end_date = st.sidebar.date_input(
        "Select Date Range",
        [df[date_col].min(), df[date_col].max()]
    )
    df = df[(df[date_col] >= pd.to_datetime(start_date)) & (df[date_col] <= pd.to_datetime(end_date))]

selected_area = st.sidebar.selectbox("Select Area", options=["All"] + sorted(df['area'].dropna().unique().tolist()))
if selected_area != "All":
    df = df[df['area'] == selected_area]

# ---------------------------------------------------------
# 🔹 Dashboard Overview
# ---------------------------------------------------------
st.title("📊 Crime Data Analysis (2020 - Present)")
st.markdown("An interactive dashboard to explore crime trends, hotspots, and demographics.")

st.write(f"**Total Records:** {len(df):,}")

# ---------------------------------------------------------
# 🔹 Crime Trend Over Time
# ---------------------------------------------------------
if date_col:
    st.subheader("📅 Crime Trend Over Time")
    trend_data = df.groupby(df[date_col].dt.to_period("M")).size().reset_index(name="count")
    trend_data[date_col] = trend_data[date_col].astype(str)
    fig_trend = px.line(trend_data, x=date_col, y="count", title="Crime Trend Over Time")
    st.plotly_chart(fig_trend, use_container_width=True)

# ---------------------------------------------------------
# 🔹 Crime Distribution by Type
# ---------------------------------------------------------
if 'crm_cd_desc' in df.columns:
    st.subheader("🕵️ Top 10 Crime Types")
    crime_counts = df['crm_cd_desc'].value_counts().head(10).reset_index()
    crime_counts.columns = ['Crime Type', 'Count']
    fig_crime = px.bar(crime_counts, x='Crime Type', y='Count', title='Top 10 Crime Types')
    st.plotly_chart(fig_crime, use_container_width=True)

# ---------------------------------------------------------
# 🔹 Crime by Area
# ---------------------------------------------------------
st.subheader("📍 Crimes by Area")
area_counts = df['area'].value_counts().reset_index()
area_counts.columns = ['Area', 'Count']
fig_area = px.bar(area_counts, x='Area', y='Count', title='Crimes by Area')
st.plotly_chart(fig_area, use_container_width=True)

# ---------------------------------------------------------
# 🔹 Map Visualization
# ---------------------------------------------------------
if 'lat' in df.columns and 'lon' in df.columns:
    st.subheader("🗺️ Crime Hotspots Map")
    st.map(df[['lat', 'lon']].dropna().sample(min(1000, len(df))))

# ---------------------------------------------------------
# 🔹 Victim Demographics
# ---------------------------------------------------------
if 'vict_age' in df.columns and 'vict_sex' in df.columns:
    st.subheader("👥 Victim Demographics")

    col1, col2 = st.columns(2)
    with col1:
        fig_age = px.histogram(df, x='vict_age', nbins=30, title="Victim Age Distribution")
        st.plotly_chart(fig_age, use_container_width=True)

    with col2:
        sex_counts = df['vict_sex'].value_counts().reset_index()
        sex_counts.columns = ['Sex', 'Count']
        fig_sex = px.pie(sex_counts, values='Count', names='Sex', title="Victim Gender Distribution")
        st.plotly_chart(fig_sex, use_container_width=True)

st.success("✅ Dashboard Loaded Successfully!")
