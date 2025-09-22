import requests
import json
from typing import Dict, Optional, Tuple
from config import OPENWEATHER_API_KEY, OPENWEATHER_BASE_URL, OPENWEATHER_UNITS


class WeatherService:
    """Service class for fetching weather data from OpenWeatherMap API."""
    
    def __init__(self):
        self.api_key = OPENWEATHER_API_KEY
        self.base_url = OPENWEATHER_BASE_URL
        self.units = OPENWEATHER_UNITS
    
    def get_weather(self, city_name: str) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Fetch weather data for a given city.
        
        Args:
            city_name (str): Name of the city to get weather for
            
        Returns:
            Tuple[bool, Optional[Dict], Optional[str]]: 
                - Success status (bool)
                - Weather data (Dict) or None if failed
                - Error message (str) or None if successful
        """
        try:
            # Prepare API request parameters
            params = {
                'q': city_name,
                'appid': self.api_key,
                'units': self.units
            }
            
            # Make API request
            response = requests.get(self.base_url, params=params, timeout=10)
            
            # Check if request was successful
            if response.status_code == 200:
                weather_data = response.json()
                return True, weather_data, None
            elif response.status_code == 404:
                return False, None, f"City '{city_name}' not found. Please check the spelling and try again."
            elif response.status_code == 401:
                return False, None, "Invalid API key. Please check your OpenWeatherMap API key."
            elif response.status_code == 429:
                return False, None, "API rate limit exceeded. Please try again later."
            else:
                return False, None, f"API request failed with status code: {response.status_code}"
                
        except requests.exceptions.Timeout:
            return False, None, "Request timed out. Please check your internet connection and try again."
        except requests.exceptions.ConnectionError:
            return False, None, "Connection error. Please check your internet connection."
        except requests.exceptions.RequestException as e:
            return False, None, f"Request error: {str(e)}"
        except json.JSONDecodeError:
            return False, None, "Invalid response format from weather API."
        except Exception as e:
            return False, None, f"Unexpected error: {str(e)}"
    
    def format_weather_data(self, weather_data: Dict) -> str:
        """
        Format weather data into a user-friendly string.
        
        Args:
            weather_data (Dict): Raw weather data from API
            
        Returns:
            str: Formatted weather information
        """
        try:
            # Extract relevant information
            city = weather_data['name']
            country = weather_data['sys']['country']
            temperature = weather_data['main']['temp']
            feels_like = weather_data['main']['feels_like']
            humidity = weather_data['main']['humidity']
            pressure = weather_data['main']['pressure']
            description = weather_data['weather'][0]['description'].title()
            wind_speed = weather_data['wind']['speed']
            visibility = weather_data.get('visibility', 'N/A')
            
            # Convert visibility from meters to kilometers if available
            if visibility != 'N/A':
                visibility = f"{visibility / 1000:.1f} km"
            
            # Format the response
            formatted_response = f"""
🌤️  Weather Information for {city}, {country}
{'=' * 50}

🌡️  Temperature: {temperature:.1f}°C (feels like {feels_like:.1f}°C)
☁️  Condition: {description}
💧 Humidity: {humidity}%
🌬️  Wind Speed: {wind_speed} m/s
📊 Pressure: {pressure} hPa
👁️  Visibility: {visibility}

Last updated: {weather_data['dt']}
            """.strip()
            
            return formatted_response
            
        except KeyError as e:
            return f"Error formatting weather data: Missing key {e}"
        except Exception as e:
            return f"Error formatting weather data: {str(e)}"
