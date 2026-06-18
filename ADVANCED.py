import csv
import requests
from config import API_KEY, BASE_URL

def weather_alerts(city):
    url = f"{BASE_URL}weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url).json()
    if "alerts" in response:
        for alert in response["alerts"]:
            print(f"⚠️ Alert: {alert['event']} - {alert['description']}")
    else:
        print("No alerts for this city.")

def export_forecast_to_csv(city, forecast_data):
    filename = f"{city}_forecast.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Datetime", "Temp (°C)", "Condition"])
        for entry in forecast_data:
            writer.writerow([entry["datetime"], entry["temp"], entry["condition"]])
    print(f"📂 Forecast exported to {filename}")

def compare_cities(city1, city2, fetch_func, parse_func):
    data1 = parse_func(fetch_func(city1))
    data2 = parse_func(fetch_func(city2))

    print("\n🌍 City Comparison:")
    print(f"{city1}: {data1['temperature']}°C, {data1['condition']}")
    print(f"{city2}: {data2['temperature']}°C, {data2['condition']}")
