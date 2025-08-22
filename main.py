import requests

def get_weather(city_name, api_key):
    """
    Get weather data for a city
    """
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if response.status_code == 200:
            return data
        else:
            print(f"Error: {data.get('message', 'City not found')}")
            return None
            
    except Exception as e:
        print(f"Error connecting to weather service: {e}")
        return None

def display_weather(weather_data):
    """
    Display weather information in a simple format
    """
    if not weather_data:
        return
    
    city = weather_data['name']
    country = weather_data['sys']['country']
    temp = weather_data['main']['temp']
    description = weather_data['weather'][0]['description']
    humidity = weather_data['main']['humidity']
    wind_speed = weather_data['wind']['speed']
    
    print("\n" + "="*40)
    print(f"Weather in {city}, {country}")
    print("="*40)
    print(f"Temperature: {temp}°C")
    print(f"Description: {description.title()}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")
    print("="*40)

def main():
    """
    Main program
    """
    print("Simple Weather App")
    print("-" * 20)
    
    # You need to get your free API key from: https://openweathermap.org/api
    api_key = ""  # Replace with your actual API key
    
    # Agar API key nahi daali hai to user se puchenge
    if api_key == "your_api_key_here":
        api_key = input("Enter your API key: ").strip()
    
    if not api_key:
        print("API key is required!")
        print("Get free API key from: https://openweathermap.org/api")
        return
    
    try:
        while True:
            city = input("\nEnter city name (or 'quit' to exit): ").strip()
            
            if city.lower() == 'quit':
                print("Goodbye!")
                break
                
            if city:
                weather_data = get_weather(city, api_key)
                display_weather(weather_data)
            else:
                print("Please enter a city name!")
                
    except KeyboardInterrupt:
        print("\n\nProgram stopped by user. Goodbye!")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        print("Program ended.")

# Run the program
if __name__ == "__main__":
    main()
