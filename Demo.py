import os
from openai import OpenAI

# Use an environment variable for the API key instead of hard-coding it.
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY environment variable is not set")

client = OpenAI(api_key=api_key)


def process_text(text):
    prompt = f"give me the output summary in 1 sentence: {text}"
    response_text = call_llm(prompt)
    return response_text


def call_llm(prompt):
    # The SDK expects the parameter name to be `messages` (plural) and roles to be
    # one of 'system', 'user', or 'assistant'. Provide a safe fallback for
    # different response shapes.
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    # Common response access pattern; fall back to stringifying the response
    # if the shape differs.
    try:
        return response.choices[0].message.content
    except Exception:
        return str(response)

def safe_parse_json(json_String):
    try:
        import json
        return json.loads(json_String)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON")
        
        
def main():   
    file_name = input("Given file Name: ")
    file = open(file_name,"r")
    content = file.read()
    file.close()
    result =  process_text(content);
    validate_result= safe_parse_json(result)
    print(validate_result)

if __name__=="__main__": main()

