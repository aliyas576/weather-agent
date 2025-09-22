from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_community.llms import OpenAI
from weather_service import WeatherService
from config import OPENAI_API_KEY
import sys
import os


class WeatherAgent:
    """LangChain-based weather agent that provides real-time weather information."""
    
    def __init__(self):
        self.weather_service = WeatherService()
        self.llm = self._initialize_llm()
        self.tools = self._create_tools()
        self.agent = self._create_agent()
    
    def _initialize_llm(self):
        """Initialize the language model."""
        if OPENAI_API_KEY:
            try:
                return ChatOpenAI(
                    model="gpt-3.5-turbo",
                    temperature=0.1,
                    api_key=OPENAI_API_KEY
                )
            except Exception as e:
                print(f"Warning: Could not initialize OpenAI model: {e}")
                print("Falling back to basic weather service...")
                return None
        else:
            print("No OpenAI API key found. Using basic weather service...")
            return None
    
    def _create_tools(self):
        """Create tools for the agent."""
        def get_weather_tool(city_name: str) -> str:
            """Get current weather information for a city."""
            success, weather_data, error = self.weather_service.get_weather(city_name)
            
            if success:
                return self.weather_service.format_weather_data(weather_data)
            else:
                return f"Error: {error}"
        
        tools = [
            Tool(
                name="get_weather",
                description="Get current weather information for any city. Input should be the city name.",
                func=get_weather_tool
            )
        ]
        
        return tools
    
    def _create_agent(self):
        """Create the LangChain agent."""
        if self.llm is None:
            return None
        
        # Define the prompt template
        prompt = PromptTemplate.from_template("""
You are a helpful weather assistant. You can provide current weather information for any city.

You have access to the following tool:
{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought: {agent_scratchpad}
        """)
        
        # Create the agent
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        return AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True
        )
    
    def get_weather_simple(self, city_name: str) -> str:
        """Simple weather retrieval without LangChain agent."""
        success, weather_data, error = self.weather_service.get_weather(city_name)
        
        if success:
            return self.weather_service.format_weather_data(weather_data)
        else:
            return f"❌ Error: {error}"
    
    def chat(self, user_input: str) -> str:
        """Process user input and return weather information."""
        if self.agent:
            try:
                response = self.agent.invoke({"input": user_input})
                return response["output"]
            except Exception as e:
                return f"Agent error: {str(e)}. Falling back to simple weather service..."
        else:
            # Fallback to simple weather service
            return self.get_weather_simple(user_input)


def main():
    """Main function to run the weather agent."""
    print("🌤️  Welcome to the Weather Agent!")
    print("=" * 50)
    print("Enter a city name to get current weather information.")
    print("Type 'quit', 'exit', or 'q' to stop the program.")
    print("=" * 50)
    
    # Initialize the weather agent
    try:
        agent = WeatherAgent()
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("\nTo fix this:")
        print("1. Create a .env file in the project directory")
        print("2. Add your OpenWeatherMap API key: OPENWEATHER_API_KEY=your_key_here")
        print("3. Get a free API key from: https://openweathermap.org/api")
        return
    
    # Interactive loop
    while True:
        try:
            user_input = input("\n🏙️  Enter city name: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'q', '']:
                print("👋 Goodbye!")
                break
            
            # Get weather information
            print("\n🔍 Fetching weather information...")
            response = agent.chat(user_input)
            print(f"\n{response}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {str(e)}")


if __name__ == "__main__":
    main()
