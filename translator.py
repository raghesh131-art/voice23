import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def text_to_code(command):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Convert user commands into Python code only."},
                {"role": "user", "content": command}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"# Error: {e}"