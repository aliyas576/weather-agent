import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# OpenWeatherMap API configuration
OPENWEATHER_BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
OPENWEATHER_UNITS = "metric"  # Use metric units (Celsius)

# Validate required API key only when imported as module
if __name__ != "__main__":
    if not OPENWEATHER_API_KEY:
        raise ValueError(
            "OPENWEATHER_API_KEY is required. Please set it in your .env file or environment variables.\n"
            "Get your free API key from: https://openweathermap.org/api"
        )

# If run directly, show setup instructions
if __name__ == "__main__":
    print("🔧 Weather Agent Configuration")
    print("=" * 40)
    
    if not OPENWEATHER_API_KEY:
        print("❌ OPENWEATHER_API_KEY is not set!")
        print("\n📋 Setup Instructions:")
        print("1. Create a .env file in this directory")
        print("2. Add your OpenWeatherMap API key:")
        print("   OPENWEATHER_API_KEY=your_api_key_here")
        print("3. Get your free API key from: https://openweathermap.org/api")
        print("\n💡 Optional: Add OpenAI API key for enhanced features:")
        print("   OPENAI_API_KEY=your_openai_key_here")
    else:
        print("✅ OPENWEATHER_API_KEY is configured!")
        if OPENAI_API_KEY:
            print("✅ OPENAI_API_KEY is configured!")
        else:
            print("ℹ️  OPENAI_API_KEY is not set (optional)")
    
    print("\n🚀 Run the weather agent with: python weather_agent.py")
