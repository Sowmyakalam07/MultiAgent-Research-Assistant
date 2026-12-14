import os
import certifi
import requests
import streamlit as st

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from langchain.tools import tool
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import PromptTemplate


# ==========================================
# LOAD ENV VARIABLES
# ==========================================

os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()

GOOGLE_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")


# ==========================================
# STREAMLIT UI
# ==========================================

st.set_page_config(
    page_title="AI Research & Weather Agent",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Research & Weather Agent")
st.write("Ask questions about anything. I can search the web and check current weather!")


# ==========================================
# INITIALIZE TOOLS
# ==========================================
search_tool = TavilySearch(
    max_results=2,
    tavily_api_key=TAVILY_API_KEY
)


@tool
def get_weather_data(city: str) -> str:
    """
    Fetch current weather information for a city.
    """

    url = "https://api.weatherstack.com/current"

    params = {
        "access_key": WEATHERSTACK_API_KEY,
        "query": city
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        if "current" not in data:
            return (
                "Could not fetch weather data: "
                + data.get("error", {}).get("info", "Unknown error")
            )

        return (
            f"City: {city}\n"
            f"Temperature: {data['current']['temperature']}°C\n"
            f"Weather: {data['current']['weather_descriptions'][0]}\n"
            f"Humidity: {data['current']['humidity']}%"
        )

    except requests.RequestException as e:
        return f"Weather API error: {str(e)}"


# ==========================================
# INITIALIZE GEMINI MODEL
# ==========================================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY
)


# ==========================================
# CREATE REACT AGENT
# ==========================================

template = """Answer the following questions as best you can.

You have access to the following tools:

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
Thought:{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)

tools = [
    search_tool,
    get_weather_data
]

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=5
)


# ==========================================
# USER INPUT
# ==========================================

question = st.text_area(
    "Enter your question:",
    placeholder="Example: Find the capital of India and its current weather.",
    height=120
)


# ==========================================
# SUBMIT BUTTON
# ==========================================

if st.button("Run Agent", type="primary"):

    if question.strip():

        with st.spinner("AI Agent is processing your question..."):

            try:
                response = agent_executor.invoke({
                    "input": question
                })

                st.success("Answer generated successfully!")

                st.subheader("Answer")
                st.write(response["output"])

            except Exception as e:
                st.error(f"Error: {str(e)}")

    else:
        st.warning("Please enter a question.")


