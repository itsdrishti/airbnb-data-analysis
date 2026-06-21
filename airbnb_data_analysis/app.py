import streamlit as st
import pandas as pd

st.title("Airbnb Data Analysis Dashboard")

df = pd.read_csv("data/AB_NYC_2019.csv")

st.write("Dataset Preview")
st.dataframe(df.head())

st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])

col1, col2, col3 = st.columns(3)

col1.metric("Total Listings", len(df))
col2.metric("Average Price", round(df["price"].mean(), 2))
col3.metric("Maximum Price", df["price"].max())
st.subheader("Room Types")

st.bar_chart(df["room_type"].value_counts())
st.subheader("Listings by Area")

st.bar_chart(df["neighbourhood_group"].value_counts())
st.subheader("Price Statistics")

st.write(df["price"].describe())
st.sidebar.title("Filters")

room = st.sidebar.selectbox(
    "Select Room Type",
    df["room_type"].unique()
)

filtered_df = df[df["room_type"] == room]

st.subheader("Filtered Data")

st.dataframe(filtered_df.head())