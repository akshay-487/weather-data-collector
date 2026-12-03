
# Weather Data Collector

## Project Overview

A Python command-line application that collects
current weather information using a public API.

It retrieves weather data based on the city name,
processes the JSON response and saves the collected
information into JSON and CSV files.

## Technologies Used

- Python
- Requests
- REST API
- JSON
- CSV
- Git and GitHub

## Features

- Search weather by city name
- Fetch current weather information
- Get temperature and humidity
- Get wind speed and precipitation
- Process JSON responses
- Save data in JSON format
- Save data in CSV format
- Handle API errors

## APIs Used

Geocoding API:
https://geocoding-api.open-meteo.com/

Weather API:
https://api.open-meteo.com/

## Installation

Clone the repository:

git clone YOUR_REPOSITORY_URL

Navigate to the project:

cd weather_data_collector

Create virtual environment:

python -m venv venv

Activate environment on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Run Project

python main.py

## Output

- output/weather.json
- output/weather.csv

## Author

Python Developer
