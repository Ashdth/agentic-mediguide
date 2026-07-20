import os
import json

from dotenv import load_dotenv
from google import genai

from graph.state import HealthState

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def symptom_analysis_node(state: HealthState):

    print("\n========== SYMPTOM ANALYSIS NODE ==========\n")

    prompt = f"""
You are an experienced medical AI.

Extract ONLY the symptoms and duration from the user's message.

Return ONLY valid JSON.

Example:

{{
    "symptoms": [
        "fever",
        "cough",
        "headache"
    ],
    "duration": "3 days"
}}

If no duration is mentioned, return:

"duration": "Unknown"

User Message:

{state["user_input"]}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    try:
        result = json.loads(text)

        state["symptoms"] = result.get("symptoms", [])
        state["duration"] = result.get("duration", "Unknown")

    except Exception:

        print("Couldn't parse Gemini response.")
        print(text)

        state["symptoms"] = []
        state["duration"] = "Unknown"

    print("Symptoms :", state["symptoms"])
    print("Duration :", state["duration"])

    return state