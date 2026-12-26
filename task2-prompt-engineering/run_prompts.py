
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# Locate repository root and load its .env file
TASK_DIR = Path(__file__).resolve().parent
ROOT_DIR = TASK_DIR.parent

load_dotenv(ROOT_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing from the root .env file.")

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key,
)

MODEL = "openai/gpt-oss-120b"


def run_prompt(version, emails):
    prompt_path = TASK_DIR / f"prompt_{version}.txt"
    output_path = TASK_DIR / f"prompt_{version}.json"

    system_prompt = prompt_path.read_text(encoding="utf-8")
    results = []

    for email in emails:
        user_message = (
            f"Subject: {email['subject']}\n"
            f"Email: {email['body']}"
        )

        print(f"Running {version} - Email {email['id']}...")

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
        )

        results.append({
            "id": email["id"],
            "subject": email["subject"],
            "expected_category": email["expected_category"],
            "model_response": response.choices[0].message.content,
        })

    output = {
        "prompt_version": version,
        "model": MODEL,
        "results": results,
    }

    output_path.write_text(
        json.dumps(output, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"Saved results to {output_path.name}")


def main():
    emails_path = TASK_DIR / "test-emails.json"
    emails = json.loads(emails_path.read_text(encoding="utf-8"))

    for version in ["v1", "v2", "v3"]:
        run_prompt(version, emails)

    print("\nAll three prompt versions tested successfully.")


if __name__ == "__main__":
    main()
