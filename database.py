
import sqlite3


DATABASE_NAME = "weather.db"


def create_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    return connection


def create_table():

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL,
            country TEXT,
            temperature REAL,
            humidity INTEGER,
            feels_like REAL,
            wind_speed REAL,
            weather_code INTEGER,
            recorded_at TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Database table is ready!")


def insert_weather(location, weather):

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO weather_records (
            city,
            country,
            temperature,
            humidity,
            feels_like,
            wind_speed,
            weather_code,
            recorded_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        location["name"],
        location["country"],
        weather["temperature_2m"],
        weather["relative_humidity_2m"],
        weather["apparent_temperature"],
        weather["wind_speed_10m"],
        weather["weather_code"],
        weather["time"]
    ))

    connection.commit()
    connection.close()

    print(f"Weather record saved for {location['name']}!")
