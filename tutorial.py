from email.mime import message

import pandas as pd
import requests
import sqlite3
from datetime import datetime


def log(message):
    print(f"{datetime.now()}: {message}") # Logge eine Nachricht mit Zeitstempel

## Extract (API) :




print("Starte API Anfrage...")

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print("Status Code: ", response.status_code)

data = response.json()

print("Erste 2 Einträge: ", data[:2]) # Zeige die ersten 2 Einträge der Daten


df = pd.DataFrame(data) # Erstelle ein DataFrame aus den Daten
print("DataFrame erstellt:")
print(df.head())


print("\n-------------------------------\n")


for post in data[:5]:  # Zeige die ersten 5 Einträge
    print(f"Post ID: {post['id']}, Title: {post['title']}")
print("\nProjekt abgeschlossen.")

print(len(data), "Einträge wurden abgerufen.")


print("\n Nur Title \n")
print(df['title'].head())  # Zeige die ersten 5 Titel aus dem DataFrame

print("\n Nur Body \n")
print(df['body'].head())  # Zeige die ersten 5 Body-Texte aus dem DataFrame

filtered_df = df[df['userId'] > 5]  # Filtere Einträge mit userId > 5
print("\n Gefilterte DataFrame (userId > 5):")
print(filtered_df.head())

df["title_length"] = df["title"].apply(len)  # Füge eine neue Spalte mit der Länge des Titels hinzu
print("\n DataFrame mit neuer Spalte 'title_length':")
print(df.head())

df_small = df[["userId", "title"]]  # Erstelle ein neues DataFrame mit nur den Spalten 'userId' und 'title'
print("\n Neues DataFrame mit nur 'userId' und 'title':")   
print(df_small.head())

print(df["title_length"].describe())  # Zeige statistische Informationen über die Länge der Titel

print(df[df["title_length"] > 50][["userId", "title", "title_length"]].head())  # Zeige Einträge mit Titel-Länge > 50

print(df[df["userId"] == 1][["id", "title"]].head())  # Zeige Einträge mit userId = 1

print(df[df["title"].str.contains("sunt")][["userId", "title"]].head())  # Zeige Einträge, deren Titel "sunt" enthält

print(df.sort_values(by="title_length", ascending=False)[["userId", "title", "title_length"]].head())  # Zeige die Einträge mit den längsten Titeln

print(df.sort_values(by="userId")[["userId", "title"]].head())  # Zeige die Einträge sortiert nach userId

df.to_csv("data/api_data.csv", index=False)  # Speichere das DataFrame als CSV-Datei ohne Index
print("\nDataFrame wurde als 'api_data.csv' gespeichert.")

df_loaded = pd.read_csv("data/api_data.csv")  # Lade die CSV-Datei zurück in ein DataFrame
print("\nGeladene DataFrame aus 'api_data.csv':")
print(df_loaded.head())

conn = sqlite3.connect("database/api_data.db")  # Erstelle eine Verbindung zur SQLite-Datenbank
df.to_sql("posts", conn, if_exists="replace", index=False)  # Speichere das DataFrame in der Datenbank
print("\nDataFrame wurde in der SQLite-Datenbank 'api_data.db' unter der Tabelle 'posts' gespeichert.")

df_sql = pd.read_sql("SELECT * FROM posts", conn)  # Lade die Daten aus der Datenbank zurück in ein DataFrame
print("\nDataFrame geladen aus der SQLite-Datenbank:")
print(df_sql.head())


df_sql_filtered = pd.read_sql("SELECT userId, title FROM posts WHERE userId > 5", conn)  # Lade gefilterte Daten aus der Datenbank
print("\nGefilterte DataFrame aus der SQLite-Datenbank (userId > 5):")
print(df_sql_filtered.head())

df_sql = pd.read_sql("SELECT userId, title FROM posts ORDER BY title_length DESC", conn)  # Lade Daten sortiert nach Titel-Länge
print("\nDataFrame aus der SQLite-Datenbank sortiert nach Titel-Länge:")    
print(df_sql.head())







def log(message):
    print(f"{datetime.now()}: {message}") # Logge eine Nachricht mit Zeitstempel

log(message="Projekt abgeschlossen.") # Logge eine Nachricht mit Zeitstempel, dass das Projekt abgeschlossen ist



