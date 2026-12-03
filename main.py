
from weather_api import get_city_coordinates, get_weather
from data_processor import process_weather
from file_handler import save_json, save_csv

import requests


def main():

    print("======================================")
    print("       WEATHER DATA COLLECTOR")
    print("======================================")

    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    try:

        # Step 1: Get city coordinates
        location = get_city_coordinates(city)

        if location is None:

            print("City not found. Please try again.")
            return

        print("\nLocation found:", location["city"])
        print("Country:", location["country"])

        # Step 2: Fetch weather information
        weather_data = get_weather(
            location["latitude"],
            location["longitude"]
        )

        # Step 3: Process weather data
        cleaned_data = process_weather(
            location,
            weather_data
        )

        # Step 4: Display weather information
        print("\n========== CURRENT WEATHER ==========")

        print("City:", cleaned_data["city"])
        print("Country:", cleaned_data["country"])

        print(
            "Temperature:",
            cleaned_data["temperature"],
            cleaned_data["temperature_unit"]
        )

        print("Feels Like:", cleaned_data["feels_like"])

        print("Weather:", cleaned_data["weather"])

        print("Humidity:", cleaned_data["humidity"], "%")

        print(
            "Wind Speed:",
            cleaned_data["wind_speed"],
            cleaned_data["wind_speed_unit"]
        )

        print("Precipitation:", cleaned_data["precipitation"])

        print("Date and Time:", cleaned_data["date_time"])

        # Step 5: Save data
        save_json(cleaned_data)

        save_csv(cleaned_data)

        print("\nWeather data collected successfully!")

    except requests.exceptions.RequestException as error:

        print("API connection error:", error)

    except (KeyError, TypeError, ValueError) as error:

        print("Data processing error:", error)


if __name__ == "__main__":

    main()
