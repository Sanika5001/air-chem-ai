import requests
import os

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_coordinates(city):

    url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"

    response = requests.get(url).json()

    lat = response[0]["lat"]
    lon = response[0]["lon"]

    return lat, lon


def get_air_quality(city):

    lat, lon = get_coordinates(city)

    url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"

    data = requests.get(url).json()

    components = data["list"][0]["components"]
    aqi = data["list"][0]["main"]["aqi"]

    return aqi, components