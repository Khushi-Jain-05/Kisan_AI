import requests

IP_API_URL = "http://ip-api.com/json/"
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

def detect_location():

    response = requests.get(IP_API_URL)
    data = response.json()

    city = data["city"]
    lat = data["lat"]
    lon = data["lon"]

    return city, lat, lon


import requests


def get_weather(lat, lon):

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,relativehumidity_2m,windspeed_10m&current_weather=true"

    r = requests.get(url)
    data = r.json()

    weather = {
        "temp": data["current_weather"]["temperature"],
        "wind": data["current_weather"]["windspeed"],
        "hourly": data["hourly"]
    }

    return weather