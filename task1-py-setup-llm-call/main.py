import os

from dotenv import load_dotenv
from openai import OpenAI


def main():
    # Load variables from the .env file into the environment
    load_dotenv()

    # Read the API key from the environment
    api_key = os.getenv("GROQ_API_KEY")

    # Stop early if the key is missing
    if not api_key:
        print("Error: GROQ_API_KEY is missing. Add it to your .env file.")
        return

    # Create an OpenAI-compatible client that points to Groq
    client = OpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=api_key,
    )

    try:
        # Send a simple chat request to a Groq model
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": "Say hello and explain what an LLM is in one short sentence.",
                }
            ],
        )

        # Get the model's text reply and print it
        reply = response.choices[0].message.content
        print("Model response:")
        print(reply)

    except Exception as e:
        # Show a friendly message if the API call fails
        print("An error occurred while calling the Groq API:")
        print(e)


if __name__ == "__main__":
    main()
