#!/usr/bin/env python3
"""
Setup script for Weather Agent
This script helps you set up the environment and API keys.
"""

import os
import sys

def create_env_file():
    """Create .env file with template values."""
    env_content = """# OpenWeatherMap API Key
# Get your free API key from: https://openweathermap.org/api
OPENWEATHER_API_KEY=your_api_key_here

# OpenAI API Key (optional, for enhanced responses)
# Get your API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_key_here
"""
    
    if os.path.exists('.env'):
        print("⚠️  .env file already exists!")
        response = input("Do you want to overwrite it? (y/N): ").strip().lower()
        if response != 'y':
            print("Keeping existing .env file.")
            return False
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Created .env file with template values")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("📦 Installing dependencies...")
    try:
        import subprocess
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False
    except FileNotFoundError:
        print("❌ pip not found. Please install Python with pip.")
        return False

def main():
    """Main setup function."""
    print("🌤️  Weather Agent Setup")
    print("=" * 30)
    
    # Check if we're in the right directory
    if not os.path.exists('weather_agent.py'):
        print("❌ Please run this script from the weather agent directory")
        return
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed at dependency installation")
        return
    
    # Create .env file
    if create_env_file():
        print("\n📋 Next Steps:")
        print("1. Edit the .env file and add your OpenWeatherMap API key")
        print("2. Get your free API key from: https://openweathermap.org/api")
        print("3. Run: python weather_agent.py")
    else:
        print("\n📋 Next Steps:")
        print("1. Edit the existing .env file with your API key")
        print("2. Get your free API key from: https://openweathermap.org/api")
        print("3. Run: python weather_agent.py")
    
    print("\n🎉 Setup complete!")

if __name__ == "__main__":
    main()
