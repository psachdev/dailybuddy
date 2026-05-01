#!/usr/bin/env python3
"""
dailybuddy – a tiny AI agent for daily life (weather, news, Q&A).
Works with DeepSeek OR OpenAI – just set LLM_PROVIDER and your API key.
"""
import os
import sys
import json
import requests
from openai import OpenAI
from ddgs import DDGS

# ---------- Tools the agent can use ----------

def web_search(query: str, max_results: int = 3) -> str:
    """Search the web using DuckDuckGo and return a text summary."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        if not results:
            return "No search results found."
        return "\n".join(
            f"- {r['title']}: {r['body']}\n  {r['href']}" for r in results
        )
    except Exception as e:
        return f"Search failed: {str(e)}"

def get_weather(city: str) -> str:
    """Fetch a human-readable weather report from wttr.in."""
    try:
        url = f"https://wttr.in/{city}?format=%C+%t+%w+%h"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            return f"Weather in {city}: {resp.text.strip()}"
        else:
            return f"Weather service returned status {resp.status_code}"
    except Exception as e:
        return f"Could not fetch weather: {str(e)}"

# ---------- LLM client setup ----------

def get_client_and_model():
    provider = os.getenv("LLM_PROVIDER", "deepseek").lower()
    if provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        if not api_key:
            sys.exit("❌ OPENAI_API_KEY not set.")
    else:  # default to deepseek
        api_key = os.getenv("DEEPSEEK_API_KEY")
        base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
        model = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
        if not api_key:
            sys.exit("❌ DEEPSEEK_API_KEY not set.")

    client = OpenAI(api_key=api_key, base_url=base_url)
    return client, model

# ---------- Tool definitions (OpenAI/DeepSeek function calling) ----------

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for current news or information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query."
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g. 'Mumbai' or 'London'"
                    }
                },
                "required": ["city"]
            }
        }
    }
]

SYSTEM_PROMPT = (
    "You are a helpful daily assistant. Answer the user's question clearly and concisely. "
    "If you need live information (weather, news, current events), use the available tools. "
    "When you use tools, summarise the results in a friendly tone."
)

def run_agent(client, model, user_message):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    # First call – model may return a tool call
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )

    assistant_message = response.choices[0].message

    # If no tool call, print answer directly
    if not assistant_message.tool_calls:
        print("\n🧠 dailybuddy:\n")
        print(assistant_message.content)
        return

    # Execute tool calls
    tool_messages = []
    for tool_call in assistant_message.tool_calls:
        func_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        if func_name == "web_search":
            result = web_search(args["query"])
        elif func_name == "get_weather":
            result = get_weather(args["city"])
        else:
            result = f"Unknown tool: {func_name}"

        tool_messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result
        })

    # Add assistant's tool call messages and tool results to the conversation
    messages.append(assistant_message)
    messages.extend(tool_messages)

    # Final call to get the summary
    final_response = client.chat.completions.create(
        model=model,
        messages=messages
    )
    print("\n🧠 dailybuddy:\n")
    print(final_response.choices[0].message.content)

# ---------- Main loop ----------

def main():
    print("👋 dailybuddy – your local AI assistant (DeepSeek/OpenAI)")
    print("   Type 'exit' to quit.\n")
    client, model = get_client_and_model()
    while True:
        try:
            user_input = input("🤔 You: ")
            if user_input.strip().lower() in ("exit", "quit"):
                print("👋 Goodbye!")
                break
            run_agent(client, model, user_input)
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
