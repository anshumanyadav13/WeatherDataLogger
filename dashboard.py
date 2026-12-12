
import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import requests
from database import create_table, insert_weather
create_table()
def add_new_city(city):

    # Find city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    geo_response = requests.get(
        geo_url,
        params=geo_params,
        timeout=15
    )

    geo_response.raise_for_status()

    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return False, "City not found!"

    location_data = geo_data["results"][0]

    location = {
        "name": location_data["name"],
        "country": location_data.get("country", "Unknown"),
        "latitude": location_data["latitude"],
        "longitude": location_data["longitude"]
    }

    # Fetch weather
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "auto"
    }

    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=15
    )

    weather_response.raise_for_status()

    weather = weather_response.json()["current"]

    # Save in SQLite
    insert_weather(location, weather)

    return True, location["name"]

st.set_page_config(
    page_title="Weather Analytics",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ Weather Data Logger")
st.caption("Weather Data Collection & Analytics System")
# Add new city section
st.subheader("➕ Add a New City")

with st.form("add_city_form"):

    new_city = st.text_input(
        "Enter city name",
        placeholder="Example: Bengaluru"
    )

    submitted = st.form_submit_button(
        "Fetch Weather & Add City"
    )

    if submitted:

        if not new_city.strip():
            st.warning("Please enter a city name.")

        else:
            try:
                with st.spinner("Fetching weather data..."):

                    success, message = add_new_city(
                        new_city.strip()
                    )

                if success:
                    st.success(
                        f"Weather data for {message} saved successfully!"
                    )
                    st.rerun()

                else:
                    st.error(message)

            except requests.RequestException as error:
                st.error(f"Weather API error: {error}")

# Read database
connection = sqlite3.connect("weather.db")

df = pd.read_sql_query(
    "SELECT * FROM weather_records ORDER BY recorded_at DESC",
    connection
)

connection.close()

if df.empty:
    st.warning("No weather records available. Run main.py first.")

else:
    # Sidebar
    st.sidebar.header("Dashboard Filters")

    cities = ["All Cities"] + sorted(df["city"].unique().tolist())

    selected_city = st.sidebar.selectbox(
        "Select City",
        cities
    )

    if selected_city != "All Cities":
        filtered_df = df[df["city"] == selected_city]
    else:
        filtered_df = df

    # Metrics
    st.subheader("Weather Overview")

    col1, col2, col3, col4 = st.columns(4)

    latest = filtered_df.iloc[0]

    col1.metric(
        "Temperature",
        f"{latest['temperature']} °C"
    )

    col2.metric(
        "Humidity",
        f"{latest['humidity']} %"
    )

    col3.metric(
        "Wind Speed",
        f"{latest['wind_speed']} km/h"
    )

    col4.metric(
        "Total Records",
        len(filtered_df)
    )

    # Temperature chart
    st.subheader("Temperature Analysis")

    chart_data = (
        filtered_df.groupby("city")["temperature"]
        .mean()
        .sort_index()
    )

    st.bar_chart(chart_data)

    # Historical data
    st.subheader("Historical Temperature Trends")

    filtered_df["recorded_at"] = pd.to_datetime(
        filtered_df["recorded_at"]
    )

    for city in filtered_df["city"].unique():

        city_data = filtered_df[
            filtered_df["city"] == city
        ].sort_values("recorded_at")

        fig, ax = plt.subplots()

        ax.plot(
            city_data["recorded_at"],
            city_data["temperature"],
            marker="o"
        )

        ax.set_title(f"{city} Temperature History")
        ax.set_xlabel("Date and Time")
        ax.set_ylabel("Temperature (°C)")

        fig.autofmt_xdate()
        st.pyplot(fig)
        plt.close(fig)

    # Database records
    st.subheader("Weather Database Records")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )
