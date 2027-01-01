
import os
import json
import requests

from datetime import date, datetime
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv


# Load API key
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    print("Error: GROQ_API_KEY is missing.")
    raise SystemExit(1)


# Connect to Groq
client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"


# Tool 1: Calculator
def calculator(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero."
        return a / b

    return "Error: Unsupported operation."


# Tool 2: Date Lookup
def get_date():
    return date.today().strftime("%d-%m-%Y")


# Tool 3: GitHub API
def get_github_user(username):

    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if not data:
            return "No GitHub user information found."

        return {
            "username": data.get("login"),
            "name": data.get("name") or "Not available",
            "public_repositories": data.get("public_repos", 0),
            "followers": data.get("followers", 0),
            "following": data.get("following", 0),
            "profile_url": data.get("html_url")
        }

    except requests.exceptions.Timeout:
        return "Error: GitHub API request timed out."

    except requests.exceptions.HTTPError as error:
        if response.status_code == 404:
            return f"Error: GitHub user '{username}' was not found."
        return f"GitHub HTTP error: {error}"

    except requests.exceptions.RequestException as error:
        return f"GitHub connection error: {error}"

    except ValueError:
        return "Error: Invalid JSON response from GitHub."


# Define tools for the AI model
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform basic mathematical calculations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "operation": {
                        "type": "string",
                        "enum": ["add", "subtract", "multiply", "divide"]
                    }
                },
                "required": ["a", "b", "operation"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_date",
            "description": "Get today's current date.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_github_user",
            "description": "Get public GitHub profile information using a username.",
            "parameters": {
                "type": "object",
                "properties": {
                    "username": {
                        "type": "string",
                        "description": "GitHub username"
                    }
                },
                "required": ["username"]
            }
        }
    }
]


# Get user question
print("AI Tool Calling Assistant - Task 5")
user_question = input("\nAsk something: ")

messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful assistant. Use the calculator for "
            "calculations, get_date for today's date, and "
            "get_github_user for public GitHub profile information. "
            "Use the tools whenever required by the user's question."
        )
    },
    {
        "role": "user",
        "content": user_question
    }
]


# Ask the AI model to select a tool
try:
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    assistant_message = response.choices[0].message

    if assistant_message.tool_calls:

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name
            arguments = json.loads(
                tool_call.function.arguments or "{}"
            )

            print(f"\nTool selected: {tool_name}")
            print(f"Arguments: {arguments}")

            # Execute selected tool
            if tool_name == "calculator":

                required = {"a", "b", "operation"}

                if not required.issubset(arguments):
                    result = "Error: Missing calculator arguments."

                elif arguments["operation"] not in {
                    "add", "subtract", "multiply", "divide"
                }:
                    result = "Error: Invalid operation."

                else:
                    result = calculator(**arguments)

            elif tool_name == "get_date":

                result = get_date()

            elif tool_name == "get_github_user":

                username = arguments.get("username")

                if not isinstance(username, str) or not username.strip():
                    result = "Error: A valid GitHub username is required."
                else:
                    result = get_github_user(username.strip())

            else:
                result = "Error: Unknown tool."

            print(f"Tool result: {result}")

            # Log tool call details
            log_file = BASE_DIR / "tool_call_log.txt"

            with open(log_file, "a", encoding="utf-8") as log:
                log.write(
                    f"Time: {datetime.now().astimezone().isoformat(timespec='seconds')}\n"
                    f"Question: {user_question}\n"
                    f"Tool: {tool_name}\n"
                    f"Arguments: {arguments}\n"
                    f"Result: {result}\n"
                    f"{'-' * 40}\n"
                )

            # Send result back to AI
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

        # Generate final response
        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        print("\nAI:", final_response.choices[0].message.content)

    else:
        print("\nAI:", assistant_message.content)

except json.JSONDecodeError:
    print("\nError: Invalid tool arguments returned by the AI.")

except Exception as error:
    print(f"\nAPI or execution error: {error}")
