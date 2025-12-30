import requests


api_key = "a8ee182b99bc45e6a72111104253012"
url = "https://api.weatherapi.com/v1/forecast.json"

city = input("please enter you'r city name: ").capitalize()

params = {
    "key": api_key,
    "q": city,
    "days": 3,
}


res = requests.get(url, params=params)
data = res.json()

current = data["current"]
condition = current["condition"]

print("\n 🌤 current weather")
print(condition["text"])
print(f"\n temp_celsios: {current['temp_c']}")
print(f"\n temp_farenhite: {current["temp_f"]}")
