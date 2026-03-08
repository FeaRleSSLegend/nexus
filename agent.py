from groq import Groq
from dotenv import load_dotenv
import os
import json
from tools import search, fetch_page

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tools = [
    {
    "type": "function",
    "function": {
        "name": "search",
        "description": "A function that returns a list of dictionaries that contain metadata and content of pages relating to a query",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The question the user asks or information the user needs."
                }
            },
            "required": ["query"]
        }
    }
},
{
    "type": "function",
    "function": {
        "name": "fetch_page",
        "description": "A function that fetches all the contents in a particular url, it returns the markdown of the page.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The URL of the page whose content we are trying to get."
                }
            },
            "required": ["url"]
        }
    }
},
]
def run_agent(query: str):
    # Set Up the messages
    messages = [
        {"role": "system", "content": "You are a web search agent. Given a user question, search the web for relevant information, fetch the most relevant page for detailed content, then provide a comprehensive answer with sources"},
        {"role":"user", "content": f"User Question: {query}."}
    ]

    # The list of available tools
    available_tools = {
        "search": search,
        "fetch_page": fetch_page
    }

    # The loop to run the agent
    while True:
        # Get a response from the model
        response = client.chat.completions.create(
            messages=messages,
            model="moonshotai/kimi-k2-instruct-0905",
            tools=tools
        )


        # Check if groq is done responnding or has more to do
        if response.choices[0].finish_reason == "tool_calls": # Groq's response to this is usually "tool_calls or stop"
            # Add groq's response to messages so it remembers what it was meant to do
            messages.append(response.choices[0].message)

            # Loop through each function the LLM called and call it
            for tool_call in response.choices[0].message.tool_calls:
                name = tool_call.function.name
                arguments = json.loads(tool_call.function.arguments)


                # Calling the function based on the tool_call
                result = available_tools[name](**arguments)

                # Append to messages
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": name,
                    "content": str(result)
                })
             
        else:
            print(response.choices[0].message.content)
            break
