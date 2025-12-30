import requests
import json
import os

API_KEY = "551d01786f0596027113d41d66427512"  # Replace with your actual key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FAVORITES_FILE = "favorites.json"

favorites = []

def load_favorites():
    global favorites
    if os.path.exists(FAVORITES_FILE):
        try:
            with open(FAVORITES_FILE, 'r') as f:
                favorites = json.load(f)
                print(f"✅ Loaded {len(favorites)} favorite cities from file.")
        except Exception as e:
            print("⚠️ Failed to load favorites:", e)
            favorites = []

def save_favorites():
    try:
        with open(FAVORITES_FILE, 'w') as f:
            json.dump(favorites, f)
        print("💾 Favorites saved.")
    except Exception as e:
        print("⚠️ Failed to save favorites:", e)

def get_weather(city_name):
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric'
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        print(f"\n✅ Weather in {city_name.title()}:")
        print(f"🌡️ Temperature: {data['main']['temp']}°C")
        print(f"🌤️ Description: {data['weather'][0]['description']}")
        print(f"💧 Humidity: {data['main']['humidity']}%")
        print(f"💨 Wind Speed: {data['wind']['speed']} m/s")
        return True
    else:
        print(f"\n❌ Couldn't fetch weather for '{city_name}'.")
        print(f"Details: {response.json().get('message')}")
        return False

def add_to_favorites(city_name):
    if city_name in favorites:
        print(f"⚠️ {city_name.title()} is already in your favorites.")
        return

    if len(favorites) >= 3:
        print("⚠️ You already have 3 favorite cities. Use 'Update' to remove one first.")
        return

    if get_weather(city_name):
        favorites.append(city_name)
        save_favorites()
        print(f"✅ {city_name.title()} added to favorites.")

def list_favorites():
    if not favorites:
        print("ℹ️ No favorite cities yet.")
    else:
        print("\n🌟 Favorite Cities Weather:")
        for fav_city in favorites:
            get_weather(fav_city)

def update_favorites():
    if not favorites:
        print("⚠️ No favorites to update.")
        return

    print("\n🔁 Current Favorites:")
    for idx, city in enumerate(favorites, start=1):
        print(f"{idx}. {city.title()}")

    try:
        choice = int(input("Enter the number of the city to remove: "))
        if 1 <= choice <= len(favorites):
            removed = favorites.pop(choice - 1)
            print(f"❌ Removed: {removed.title()}")
            new_city = input("Enter the name of a new city to add: ").strip()
            add_to_favorites(new_city)
            save_favorites()
        else:
            print("⚠️ Invalid choice.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

def main_menu():
    load_favorites()  # 🔁 Load favorites on startup

    while True:
        print("\n===== Weather App Menu =====")
        print("1. Search Weather by City")
        print("2. Add City to Favorites")
        print("3. View Favorite Cities")
        print("4. Update Favorite Cities")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            city = input("Enter a city name: ")
            get_weather(city)

        elif choice == '2':
            city = input("Enter a city name to add to favorites: ")
            add_to_favorites(city)

        elif choice == '3':
            list_favorites()

        elif choice == '4':
            update_favorites()

        elif choice == '5':
            print("👋 Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main_menu()
