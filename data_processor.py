
def get_weather_description(weather_code):

    weather_conditions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm"
    }

    return weather_conditions.get(
        weather_code,
        "Unknown weather condition"
    )


def process_weather(location, weather_data):

    current = weather_data["current"]

    weather_code = current["weather_code"]

    cleaned_data = {

        "city": location["city"],

        "country": location["country"],

        "temperature": current["temperature_2m"],

        "feels_like": current["apparent_temperature"],

        "humidity": current["relative_humidity_2m"],

        "wind_speed": current["wind_speed_10m"],

        "precipitation": current["precipitation"],

        "weather": get_weather_description(weather_code),

        "weather_code": weather_code,

        "is_day": current["is_day"],

        "date_time": current["time"],

        "temperature_unit": weather_data["current_units"]["temperature_2m"],

        "wind_speed_unit": weather_data["current_units"]["wind_speed_10m"]

    }

    return cleaned_data
