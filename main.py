from weather_api import fetch_current_weather, fetch_forecast
from weather_parser import parse_current_weather, parse_forecast
from weather_display import display_current_weather, display_forecast

def main():
    while True:
        city = input("\nEnter city name (or 'exit' to quit): ")
        if city.lower() == "exit":
            break

        current_data = fetch_current_weather(city)
        forecast_data = fetch_forecast(city)

        parsed_current = parse_current_weather(current_data)
        parsed_forecast = parse_forecast(forecast_data)

        display_current_weather(parsed_current)
        display_forecast(parsed_forecast)

if __name__ == "__main__":
    main()
