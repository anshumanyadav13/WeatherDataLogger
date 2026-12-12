
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


# Connect to database
connection = sqlite3.connect("weather.db")

# Read weather records
df = pd.read_sql_query(
    "SELECT * FROM weather_records",
    connection
)

connection.close()


# Check whether data exists
if df.empty:
    print("No weather records found!")
    print("Run main.py first to collect weather data.")

else:

    print("\n========== WEATHER DATA ANALYSIS ==========")

    # Basic information
    print("\nTotal Records:", len(df))
    print("Cities:", df["city"].nunique())

    # Average temperature by city
    print("\nAverage Temperature by City:")
    print(
        df.groupby("city")["temperature"]
        .mean()
        .round(2)
    )

    # Average humidity by city
    print("\nAverage Humidity by City:")
    print(
        df.groupby("city")["humidity"]
        .mean()
        .round(2)
    )

    # Highest temperature
    highest = df.loc[df["temperature"].idxmax()]

    print("\nHighest Temperature:")
    print(
        highest["city"],
        highest["temperature"],
        "°C"
    )

    # Lowest temperature
    lowest = df.loc[df["temperature"].idxmin()]

    print("\nLowest Temperature:")
    print(
        lowest["city"],
        lowest["temperature"],
        "°C"
    )

    # Average temperature chart
    average_temp = df.groupby("city")["temperature"].mean()

    average_temp.plot(
        kind="bar",
        title="Average Temperature by City",
        xlabel="City",
        ylabel="Temperature (°C)",
        rot=0
    )

    plt.tight_layout()
    plt.show()

    # Historical temperature chart
    df["recorded_at"] = pd.to_datetime(df["recorded_at"])

    for city in df["city"].unique():

        city_data = df[df["city"] == city].sort_values("recorded_at")

        plt.plot(
            city_data["recorded_at"],
            city_data["temperature"],
            marker="o",
            label=city
        )

    plt.title("Historical Temperature Trends")
    plt.xlabel("Recorded Date and Time")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
