import json
from weather_api import fetch_current_weather, fetch_forecast
from weather_parser import parse_current_weather, parse_forecast
from weather_display import display_current_weather, display_forecast

FAVORITES_FILE = "favorites.json"

def load_favorites():
    try:
        with open(FAVORITES_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_favorites(favorites):
    with open(FAVORITES_FILE, "w") as f:
        json.dump(favorites, f)

def add_favorite(city):
    favorites = load_favorites()
    if city not in favorites:
        favorites.append(city)
        save_favorites(favorites)
        print(f"✅ {city} added to favorites.")
    else:
        print(f"⚠️ {city} is already in favorites.")

def show_menu():
    print("\n=== Weather App Menu ===")
    print("1. Current Weather")
    print("2. Forecast")
    print("3. Favorites")
    print("4. Settings")
    print("5. Exit")

def run_ui():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            city = input("Enter city: ")
            data = fetch_current_weather(city)
            parsed = parse_current_weather(data)
            display_current_weather(parsed)

        elif choice == "2":
            city = input("Enter city: ")
            data = fetch_forecast(city)
            parsed = parse_forecast(data)
            display_forecast(parsed)

        elif choice == "3":
            favorites = load_favorites()
            print("\n⭐ Favorites:", favorites)
            city = input("Enter city to add to favorites: ")
            add_favorite(city)

        elif choice == "4":
            print("\n⚙️ Settings: (future expansion for units, display options)")

        elif choice == "5":
            print("Exiting Weather App...")
            break

        else:
            print("Invalid choice. Try again.")
