import os
import json
from dotenv import load_dotenv
from google import genai
from prompts import SYSTEM_PROMPT

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_analogies(concept: str, learner_background: str) -> dict:
    user_message = f"CONCEPT: {concept}\nLEARNER_BACKGROUND: {learner_background}"
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "response_mime_type": "application/json",
            "temperature": 0.7,
        }
    )
    
    return json.loads(response.text)


# Quick test
if __name__ == "__main__":
    result = generate_analogies(
        concept="recursion",
        learner_background="I'm a chef who runs a restaurant"
    )
    print(json.dumps(result, indent=2))