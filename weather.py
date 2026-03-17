import requests

API_KEY = "1f5cbcc0c0c3f3911c121dbec36e4211"

def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    data = response.json()

    if data["cod"] != 200:
        print("City not found")
        return

    city_name = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather_description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\nWeather Information")
    print("-------------------")
    print(f"City: {city_name}")
    print(f"Temperature: {temperature}°C")
    print(f"Weather: {weather_description}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")


def main():

    city = input("Enter city name: ")

    get_weather(city)


if __name__ == "__main__":
    main()
