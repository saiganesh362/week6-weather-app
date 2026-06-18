def display_current_weather(parsed_data):
    if not parsed_data:
        print("No weather data available.")
        return
    print(f"\n🌍 City: {parsed_data['city']}")
    print(f"🌡️ Temp: {parsed_data['temperature']}°C")
    print(f"☁️ Condition: {parsed_data['condition']}")
    print(f"💧 Humidity: {parsed_data['humidity']}%\n")

def display_forecast(parsed_forecast):
    if not parsed_forecast:
        print("No forecast data available.")
        return
    print("\n📅 Forecast:")
    for entry in parsed_forecast:
        print(f"{entry['datetime']} | {entry['temp']}°C | {entry['condition']}")
