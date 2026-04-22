# # services/weather.py

# import requests
# from config import OPENWEATHER_API_KEY


# def get_weather(city):
#     url = (
#         f"https://api.openweathermap.org/data/2.5/weather"
#         f"?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
#     )

#     res = requests.get(url, timeout=10).json()

#     # ✅ SAFETY CHECK
#     if "main" not in res:
#         return {
#             "temperature": "N/A",
#             "description": "Weather data not available"
#         }

#     return {
#         "temperature": res["main"].get("temp", "N/A"),
#         "description": res["weather"][0].get("description", "N/A")
#     }




import os
import requests


def get_weather(city):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        return {
            "temperature": "N/A",
            "description": "API key missing"
        }

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    try:
        res = requests.get(url, timeout=10).json()

        if "main" not in res:
            return {
                "temperature": "N/A",
                "description": "Weather data not available"
            }

        return {
            "temperature": res["main"].get("temp", "N/A"),
            "description": res["weather"][0].get("description", "N/A")
        }

    except Exception as e:
        print("Weather API error:", e)
        return {
            "temperature": "N/A",
            "description": "Error fetching weather"
        }