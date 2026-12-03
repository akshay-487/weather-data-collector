
import json
import csv
import os


def save_json(data):

    os.makedirs("output", exist_ok=True)

    file_path = "output/weather.json"

    weather_records = []

    # Check whether the JSON file already exists
    if os.path.exists(file_path):

        with open(file_path, "r", encoding="utf-8") as file:

            try:
                weather_records = json.load(file)

            except json.JSONDecodeError:
                weather_records = []

    # Add new weather record
    weather_records.append(data)

    # Save all records
    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(weather_records, file, indent=4)

    print("JSON file saved successfully!")


def save_csv(data):

    os.makedirs("output", exist_ok=True)

    file_path = "output/weather.csv"

    file_exists = os.path.exists(file_path)

    fieldnames = data.keys()

    with open(
        file_path,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        # Write column names only for a new or empty file
        if not file_exists or os.path.getsize(file_path) == 0:
            writer.writeheader()

        writer.writerow(data)

    print("CSV file saved successfully!")
