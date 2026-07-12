import requests

def get_weather(latitude: float, longitude: float):
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )

    response = requests.get(url)
    data=response.json()

    current=data["current"]

    wind_speed=current["wind_speed_10m"]

    if wind_speed>30:
           risk="High"

    elif wind_speed>20:
           risk="Medium"

    else:
           risk="Low"

    return {
        "location":{
            "latitude": data["latitude"],
            "longitude": data["longitude"]
        },
        "weather": {
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "wind_speed": current["wind_speed_10m"],
            "risk": risk
           
        }
    }

    