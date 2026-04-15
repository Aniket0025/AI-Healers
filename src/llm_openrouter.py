import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def call_llm(prompt):
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "meta-llama/llama-3-8b-instruct",
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            }
        )

        data = response.json()

        # 🔍 DEBUG (IMPORTANT)
        print("🔴 RAW LLM RESPONSE:", data)

        # ✅ SAFE CHECK
        if "choices" in data:
            return data["choices"][0]["message"]["content"]
        else:
            return f"LLM Error: {data}"

    except Exception as e:
        return f"LLM Exception: {str(e)}"