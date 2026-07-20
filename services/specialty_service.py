import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def predict_specialty(parsed_data):

    prompt = f"""
You are an experienced physician.

Based on the following prescription, determine the MOST APPROPRIATE medical specialist.

Return ONLY valid JSON.

Example:

{{
    "specialty": "Cardiologist"
}}

Prescription:

{parsed_data}
"""

    print("\nSending prescription to Gemini...\n")

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    print("\nGemini Response:\n")
    print(text)

    # Remove markdown if Gemini wraps the JSON
    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    try:
        result = json.loads(text)
        return result["specialty"]

    except Exception as e:
        print("\nJSON Parsing Error:")
        print(e)
        print(text)

        return "General Physician"