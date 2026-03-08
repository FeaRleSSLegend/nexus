from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search(query: str):
    try:
        response = tavily_client.search(query=query, max_results=3, search_depth="basic")
        return [{"title":r["title"],"url":r["url"],"content":r["content"]} for r in response["results"]]
    except Exception as e:
        return f"Error: {e}"

def fetch_page(url: str):
    try:
        response = tavily_client.extract(url, extract_depth="basic",format="markdown")
        result = response["results"][0]["raw_content"]
        return result[:3000]
    except Exception as e:
        return f"Error: {e}"

