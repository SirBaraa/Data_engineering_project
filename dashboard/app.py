import streamlit as st
import pandas as pd
import sqlite3


# Titel der Seite
st.title("Data Engineering Dashboard")


# Datenbank laden
conn = sqlite3.connect("database/api_data.db")
df = pd.read_sql("SELECT * FROM posts", conn)


# Daten anzeigen
st.subheader("Datenübersicht")
st.write(df.head())


# Filter
st.subheader("Filter nach userId")
user_id = st.slider("Wähle userId", 1, 10, 1)

filtered_df = df[df["userId"] == user_id]
st.write(filtered_df)


# Diagramm
st.subheader("Anzahl Einträge pro userId")
counts = df["userId"].value_counts().sort_index()

st.bar_chart(counts)

