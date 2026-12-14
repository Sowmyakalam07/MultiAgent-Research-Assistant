# 🤖 AI Research & Weather Agent

An AI-powered research and weather assistant built using **Streamlit, LangChain, and Google Gemini**. The application uses an AI agent to search the web for information and retrieve real-time weather details for any city.

## 🌐 Live Demo

**Try the application here:**  
https://ai-research-weather-agent-zfpo.onrender.com/

## ✨ Features

- **AI-Powered Responses:** Uses Google Gemini 2.5 Flash to understand and answer user questions.
- **Web Search:** Integrates Tavily Search to retrieve relevant information from the internet.
- **Real-Time Weather:** Uses the Weatherstack API to fetch current weather information for a given city.
- **LangChain ReAct Agent:** Uses the Reasoning and Acting (ReAct) framework to decide which tools to execute based on the user's question.
- **Multiple Tool Integration:** Combines web search and weather tools in a single AI agent.
- **Interactive UI:** Provides a simple and user-friendly interface built with Streamlit.
- **Error Handling:** Handles API errors and invalid user inputs.

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- Google Gemini 2.5 Flash
- Tavily Search API
- Weatherstack API
- Python-dotenv
- Requests

## ⚙️ How It Works

1. The user enters a question in the Streamlit application.
2. The LangChain ReAct agent processes the question.
3. The Gemini model determines which tool is required.
4. If web information is needed, the agent uses Tavily Search.
5. If weather information is needed, the agent calls the custom Weatherstack API tool.
6. The agent combines the tool results and generates a final response.
7. The answer is displayed in the Streamlit interface.

## 📂 Project Structure

```text
ai-research-weather-agent/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 🔑 Environment Variables

Create a `.env` file in the project directory and add your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
WEATHERSTACK_API_KEY=your_weatherstack_api_key
```

**Note:** Never upload your `.env` file or expose your API keys on GitHub.

## 🚀 Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd ai-research-weather-agent
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## 💡 Example Queries

Try asking the agent:

- Find the capital of India and its current weather.
- Search for the latest developments in Artificial Intelligence.
- Find information about Python and check the weather in Hyderabad.
- What are the latest trends in Machine Learning?

## ☁️ Deployment

The application is deployed using **Render**.

Live application: https://ai-research-weather-agent-zfpo.onrender.com/

## 👩‍💻 Project Overview

This project demonstrates the integration of Large Language Models (LLMs), AI agents, external APIs, and web search tools to build an intelligent assistant capable of handling multiple tasks.

It explores how LangChain agents can dynamically select and use external tools to answer user queries.

---

⭐ If you find this project interesting, feel free to explore the live application!