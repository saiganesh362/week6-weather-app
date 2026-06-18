from datetime import datetime

def parse_current_weather(data):
    if not data:
        return None
    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "condition": data["weather"][0]["description"],
        "humidity": data["main"]["humidity"]
    }

def parse_forecast(data):
    if not data:
        return None
    forecast_list = []
    for item in data["list"][:5]:  # next 5 entries
        forecast_list.append({
            "datetime": datetime.fromtimestamp(item["dt"]).strftime("%Y-%m-%d %H:%M"),
            "temp": item["main"]["temp"],
            "condition": item["weather"][0]["description"]
        })
    return forecast_list
