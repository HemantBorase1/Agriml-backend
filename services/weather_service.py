import requests

API_KEY = "a8fe6c14f1384f11d87c63fef38d3170"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url).json()

    return res["main"]["temp"]