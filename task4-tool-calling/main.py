
import os
import json
from datetime import date
from pathlib import Path

from openai import OpenAI
from dotenv import load_dotenv


# Load API key from the root .env file
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    print("Error: GROQ_API_KEY is missing. Please check your .env file.")
    raise SystemExit(1)


# Connect to Groq API
client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"


# Tool 1: Calculator
def calculator(a, b, operation):
    """Perform a basic mathematical calculation."""

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b

    else:
        return "Error: Unsupported operation"


# Tool 2: Date Lookup
def get_date():
    """Return today's date."""
    return date.today().strftime("%d-%m-%Y")


# Describe the available tools to the AI model
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform addition, subtraction, multiplication or division.",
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
    }
]


# Ask the user for a question
print("AI Tool Calling Assistant")
user_question = input("\nAsk something: ")

messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful assistant. Use the available tools "
            "whenever the user's question requires a calculation "
            "or today's date."
        )
    },
    {
        "role": "user",
        "content": user_question
    }
]


# Send the question to the AI model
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

            # Execute the selected Python tool
            if tool_name == "calculator":
                required_keys = {"a", "b", "operation"}

                if not required_keys.issubset(arguments):
                    result = "Error: Missing calculator arguments."
                elif arguments["operation"] not in {
                    "add", "subtract", "multiply", "divide"
                }:
                    result = "Error: Invalid calculator operation."
                else:
                    result = calculator(**arguments)

            elif tool_name == "get_date":
                result = get_date()

            else:
                result = "Error: Unknown tool."

            print(f"Tool result: {result}")

            # Save tool call details in the log file
            log_file = BASE_DIR / "tool_call_log.txt"

            with open(log_file, "a", encoding="utf-8") as log:
                log.write(
                    f"Tool: {tool_name}\n"
                    f"Arguments: {arguments}\n"
                    f"Result: {result}\n"
                    f"{'-' * 40}\n"
                )

            # Send the tool result back to the AI model
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

        # Ask the model to generate its final response
        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        print("\nAI:", final_response.choices[0].message.content)

    else:
        print("\nAI:", assistant_message.content)

except json.JSONDecodeError:
    print("\nError: The AI returned invalid tool arguments.")

except Exception as error:
    print(f"\nAPI or execution error: {error}")
