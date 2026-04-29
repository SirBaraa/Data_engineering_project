import pandas as pd  # Bibliothek für Datenverarbeitung (Tabellen)
import requests  # Bibliothek für API-Anfragen (HTTP Requests)
import sqlite3  # Bibliothek für SQLite-Datenbanken
from datetime import datetime  # Für Zeitstempel im Logging


def log(message):  # Funktion zum Loggen von Nachrichten
    print(f"{datetime.now()}: {message}")  # Gibt Nachricht mit aktuellem Zeitstempel aus


# -------------------------
# EXTRACT (Daten holen)
# -------------------------
def extract_data():  # Funktion zum Abrufen der Daten von der API
    log("Starte API Anfrage...")  # Log: API Anfrage beginnt

    url = "https://jsonplaceholder.typicode.com/posts"  # API-Endpunkt

    response = requests.get(url)  # Sende GET-Anfrage an die API

    if response.status_code != 200:  # Prüfe, ob Anfrage erfolgreich war
        raise Exception(f"Fehler bei der Anfrage: {response.status_code}")  # Fehler werfen wenn nicht 200

    data = response.json()  # JSON-Daten in Python-Objekt (Liste/Dictionaries) umwandeln

    log("API Anfrage abgeschlossen.")  # Log: Anfrage beendet
    log("Daten erfolgreich geladen.")  # Log: Daten erfolgreich extrahiert

    return data  # Rückgabe der geladenen Daten


# -------------------------
# TRANSFORM (Daten verarbeiten)
# -------------------------
def transform_data(data):  # Funktion zur Verarbeitung der Daten
    log("Starte Daten-Transformation...")  # Log: Transformation beginnt

    df = pd.DataFrame(data)  # JSON → DataFrame (Tabelle)

    df["title_length"] = df["title"].apply(len)  # Neue Spalte: Länge des Titels berechnen

    log("Daten-Transformation abgeschlossen.")  # Log: Transformation beendet

    return df  # Rückgabe des DataFrames


# -------------------------
# LOAD (Speichern)
# -------------------------
def load_data(df):  # Funktion zum Speichern der Daten
    log("Speichere Daten...")  # Log: Speichern beginnt

    df.to_csv("data/api_data.csv", index=False)  # Speichert DataFrame als CSV ohne Index-Spalte

    conn = sqlite3.connect("database/api_data.db")  # Verbindung zur SQLite-Datenbank herstellen

    df.to_sql("posts", conn, if_exists="replace", index=False)  
    # Speichert DataFrame in Tabelle "posts"
    # if_exists="replace" → Tabelle wird überschrieben

    conn.close()  # Verbindung zur Datenbank schließen

    log("Daten erfolgreich gespeichert.")  # Log: Speichern erfolgreich


# -------------------------
# MAIN PIPELINE
# -------------------------
def run_pipeline():  # Hauptfunktion, die alle Schritte verbindet
    log("Pipeline gestartet.")  # Log: Pipeline beginnt

    try:
        data = extract_data()  # Schritt 1: Daten holen
        df = transform_data(data)  # Schritt 2: Daten verarbeiten
        load_data(df)  # Schritt 3: Daten speichern

        log("Pipeline erfolgreich abgeschlossen.")  # Log: Alles erfolgreich

    except Exception as e:  # Fehler abfangen
        log(f"Fehler in der Pipeline: {e}")  # Fehler loggen


# -------------------------
# STARTPUNKT
# -------------------------
if __name__ == "__main__":  # Prüft, ob Script direkt ausgeführt wird
    run_pipeline()  # Startet die Pipeline


