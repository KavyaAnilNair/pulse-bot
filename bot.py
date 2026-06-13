import requests
from datetime import datetime

def get_weather():
    city = "Calicut"

    try:
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=10)
        data = response.json()

        current = data["current_condition"][0]

        return {
            "city": city,
            "temp": current["temp_C"],
            "condition": current["weatherDesc"][0]["value"]
        }

    except Exception as e:
        print("Weather error:", e)
        return None

def get_quote():
    try:
        response = requests.get(
            "https://zenquotes.io/api/random",
            timeout=10
        )

        quote = response.json()[0]

        return {
            "text": quote["q"],
            "author": quote["a"]
        }

    except Exception as e:
        print("Quote error:", e)
        return None

def build_report(weather, quote):
    return f"""
PULSE DAILY REPORT
==================

Date: {datetime.now()}

WEATHER
--------
City: {weather['city']}
Temperature: {weather['temp']}°C
Condition: {weather['condition']}

QUOTE OF THE DAY
----------------
"{quote['text']}"

- {quote['author']}
"""

def save_report(report):
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report)

def main():
    weather = get_weather()
    quote = get_quote()

    if weather and quote:
        report = build_report(weather, quote)

        print(report)

        save_report(report)

        print("Report saved successfully")

if __name__ == "__main__":
    main()
