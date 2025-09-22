# Weather Agent 🌤️

A Python-based weather agent that provides real-time weather information for any city using the OpenWeatherMap API and LangChain for conversation management.

## Features

- 🌍 Get weather information for any city worldwide
- 🤖 Built with LangChain for intelligent conversation flow
- 🛡️ Comprehensive error handling for API failures and invalid cities
- 🎨 User-friendly formatted output with emojis
- ⚡ Easy to run from terminal
- 🔧 Fallback mode when OpenAI API is not available

## Installation

1. **Clone or download the project files**

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get your OpenWeatherMap API key:**
   - Visit [OpenWeatherMap API](https://openweathermap.org/api)
   - Sign up for a free account
   - Get your API key

4. **Set up environment variables:**
   Create a `.env` file in the project directory:
   ```
   OPENWEATHER_API_KEY=your_api_key_here
   OPENAI_API_KEY=your_openai_key_here  # Optional
   ```

## Usage

### Basic Usage
```bash
python weather_agent.py
```

### Interactive Mode
The agent will start in interactive mode where you can:
- Enter city names to get weather information
- Type `quit`, `exit`, or `q` to stop the program
- Use `Ctrl+C` to exit

### Example Session
```
🌤️  Welcome to the Weather Agent!
==================================================
Enter a city name to get current weather information.
Type 'quit', 'exit', or 'q' to stop the program.
==================================================

🏙️  Enter city name: London

🔍 Fetching weather information...

🌤️  Weather Information for London, GB
==================================================

🌡️  Temperature: 15.2°C (feels like 14.8°C)
☁️  Condition: Partly Cloudy
💧 Humidity: 65%
🌬️  Wind Speed: 3.2 m/s
📊 Pressure: 1013 hPa
👁️  Visibility: 10.0 km

Last updated: 1703123456
```

## Configuration

### Required Configuration
- `OPENWEATHER_API_KEY`: Your OpenWeatherMap API key (required)

### Optional Configuration
- `OPENAI_API_KEY`: Your OpenAI API key for enhanced LangChain functionality (optional)

## Error Handling

The agent handles various error scenarios:
- ❌ City not found
- ❌ Invalid API key
- ❌ API rate limit exceeded
- ❌ Network connection issues
- ❌ API service unavailable

## Project Structure

```
weather-agent/
├── weather_agent.py      # Main agent implementation
├── weather_service.py    # Weather API service
├── config.py            # Configuration management
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── .env                # Environment variables (create this)
```

## Dependencies

- `langchain`: For agent conversation management
- `langchain-openai`: For OpenAI integration
- `langchain-community`: For community tools
- `requests`: For API calls
- `python-dotenv`: For environment variable management

## API Limits

- OpenWeatherMap free tier: 1,000 calls/day
- OpenAI API: Pay-per-use (if using OpenAI features)

## Troubleshooting

### Common Issues

1. **"OPENWEATHER_API_KEY is required"**
   - Make sure you've created a `.env` file with your API key
   - Verify the API key is correct

2. **"City not found"**
   - Check the spelling of the city name
   - Try using the full city name with country (e.g., "London, UK")

3. **"API rate limit exceeded"**
   - Wait a moment before making another request
   - Consider upgrading your OpenWeatherMap plan

4. **Connection errors**
   - Check your internet connection
   - Verify the API service is available

## License

This project is open source and available under the MIT License.
