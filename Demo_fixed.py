import os
from openai import OpenAI

# Use an environment variable for the API key instead of hard-coding it.
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY environment variable is not set")

client = OpenAI(api_key=api_key)


def process_text(text):
    prompt = f"give me the output summary in 1 sentence: {text}"
    return call_llm(prompt)


def call_llm(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        return response.choices[0].message.content
    except Exception:
        return str(response)


def safe_parse_json(json_string):
    import json
    try:
        return json.loads(json_string)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON")


def main():
    file_name = input("Given file Name: ")
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"File not found: {file_name}")
        return

    result = process_text(content)
    try:
        validated = safe_parse_json(result)
        print(validated)
    except ValueError:
        # If the model didn't return JSON, just print the raw text.
        print(result)


if __name__ == "__main__":
    main()
