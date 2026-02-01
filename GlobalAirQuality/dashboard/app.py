import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3

st.set_page_config(
    page_title="Global Air Quality Analytics",
    layout="wide"
)


conn = sqlite3.connect("aqi.db")
df = pd.read_sql("SELECT * FROM clean_aqi", conn)
conn.close()

st.title("🌍 Global Air Quality Analytics Dashboard")
st.markdown(
    "Analyzing global air pollution severity using AQI and pollutant data"
)


col1, col2, col3, col4 = st.columns(4)

col1.metric("Average AQI", round(df["aqi"].mean(), 2))
col2.metric("Max AQI Recorded", int(df["aqi"].max()))
col3.metric(
    "Hazardous Locations",
    df[df["aqi_category"] == "Hazardous"].shape[0]
)
col4.metric(
    "Dominant Pollutant",
    df[["pm25", "no2", "o3", "co"]].mean().idxmax().upper()
)


st.subheader("AQI Category Distribution")

fig_cat = px.bar(
    df.groupby("aqi_category").size().reset_index(name="count"),
    x="aqi_category",
    y="count",
    color="aqi_category",
    title="Distribution of AQI Categories"
)
st.plotly_chart(fig_cat, use_container_width=True)


st.subheader("Global AQI Map")

fig_map = px.scatter_geo(
    df,
    lat="latitude",
    lon="longitude",
    color="aqi_category",
    size="aqi",
    hover_data=["aqi", "pm25", "no2", "o3", "co"],
    title="Geographical Distribution of AQI",
    projection="natural earth"
)
st.plotly_chart(fig_map, use_container_width=True)


st.subheader("Average Pollutant Levels")

pollutants = df[["pm25", "no2", "o3", "co"]].mean().reset_index()
pollutants.columns = ["Pollutant", "Average Level"]

fig_poll = px.bar(
    pollutants,
    x="Pollutant",
    y="Average Level",
    title="Average Pollutant Contribution"
)
st.plotly_chart(fig_poll, use_container_width=True)


st.subheader("AQI vs Composite Pollution Score")

fig_scatter = px.scatter(
    df,
    x="pollution_score",
    y="aqi",
    color="aqi_category",
    opacity=0.6,
    title="Relationship Between Pollution Score and AQI"
)
st.plotly_chart(fig_scatter, use_container_width=True)
