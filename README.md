📄 README.md
markdown
# 🌦️ Weather App

A modular Python application that fetches and displays weather data using the OpenWeatherMap API.  
Built with a clean structure: API client, data parser, display module, user interface, and advanced features.

---

## 📂 Project Structure
weather_app/
│── config.py              # API key & base URL
│── weather_api.py         # Fetch current weather & forecast
│── weather_parser.py      # Parse JSON responses
│── weather_display.py     # Display weather data
│── ui.py                  # Menu system, favorites, settings
│── advanced.py            # Alerts, CSV export, city comparison
│── main.py                # Entry point
│── favorites.json         # Stores favorite cities
│── requirements.txt       # Dependencies
│── .env                   # API key (not committed)
│── README.md              # Documentation

Code

---

## 🚀 Features
- **Current Weather**: Fetch and display live weather data.
- **Forecast**: Show upcoming weather summaries.
- **Favorites**: Save and manage favorite cities.
- **Settings**: Customize units and display options.
- **Advanced Features**:
  - Weather alerts & warnings
  - Historical weather data
  - Location detection by IP
  - Export forecast to CSV
  - Compare weather between cities

---

## ⚙️ Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/weather-app.git
   cd weather-app
Install dependencies:

bash
pip install -r requirements.txt
Create a .env file:

Code
OPENWEATHER_API_KEY=your_api_key_here
Run the app:

bash
python main.py
