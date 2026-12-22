import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

def get_current_weather(city):
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise RuntimeError("API_KEY is not configured")
    print(api_key)
    url = f"https://api.openweathermap.org/data/2.5/weather?appid={api_key}&q={city}&units=imperial"
    response = requests.get(url, timeout=10)
    return response.json()

if __name__ == "__main__":
    print(get_current_weather())