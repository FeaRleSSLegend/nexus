# Nexus

AI-powered web search agent that searches the web, fetches page content, and delivers summarized answers with sources. Built as a standalone module for EDITH.

## How it works
1. You ask a question in natural language
2. The agent searches the web using Tavily
3. It fetches the most relevant page for detailed content
4. Groq's LLM synthesizes the information into a clear answer with sources

## Setup
1. Clone the repo
2. Run `uv sync`
3. Add your API keys to a `.env` file:
```
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```
4. Run `uv run main.py`

## Tech
- Python
- Groq API (moonshotai/kimi-k2)
- Tavily Search API
- uv for package management