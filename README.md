# Weather Data Logger & Analytics System

## Project Overview

The Weather Data Logger & Analytics System is a Python-based application that collects weather information from multiple cities, stores the data in an SQLite database, and presents weather statistics through an interactive Streamlit dashboard.

The project demonstrates API integration, database management, data collection, and data visualization.

## Features

- Fetch real-time weather information using Open-Meteo API.
- Support multiple cities.
- Store weather records in SQLite.
- Automatically collect weather data at configurable intervals.
- Analyze historical weather records using Pandas.
- Generate temperature comparison and historical trend charts.
- Interactive Streamlit dashboard.
- Add new cities directly from the dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Open-Meteo API | Weather data |
| SQLite | Database |
| Pandas | Data analysis |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## Project Structure

```text
WeatherDataLogger/
├── main.py
├── database.py
├── analytics.py
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd WeatherDataLogger
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

**Collect Weather Data**

```bash
python main.py
```

**Perform Data Analysis**

```bash
python analytics.py
```

**Launch Dashboard**

```bash
streamlit run dashboard.py
```

The SQLite database and weather records are created locally as the application runs.

## Weather Data Source

Open-Meteo API: https://open-meteo.com/

## Project Purpose

This project was developed to gain practical experience in Python programming, REST API integration, SQL database operations, data analysis, and dashboard development.

## Author

Anshuman Yadav

B.Sc. Information Technology Student