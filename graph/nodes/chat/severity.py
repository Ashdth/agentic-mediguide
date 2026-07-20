import os
import json

from dotenv import load_dotenv
from google import genai

from graph.state import HealthState

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def severity_node(state: HealthState):

    print("\n========== SEVERITY NODE ==========\n")

    prompt = f"""
You are an experienced emergency physician.

Based on the following information, determine the severity.

Symptoms:
{state["symptoms"]}

Duration:
{state["duration"]}

Mood:
{state["mood"]}

Return ONLY valid JSON.

Example:

{{
    "severity":"High"
}}

Possible values:

- Low
- Medium
- High
- Emergency

Rules:

- Chest pain + shortness of breath = Emergency
- Difficulty breathing = Emergency
- Unconscious = Emergency
- High fever for many days = High
- Mild fever = Low
- Unknown cases = Medium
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

        state["severity"] = result["severity"]

    except Exception:

        print(text)

        state["severity"] = "Medium"

    print(f"Severity : {state['severity']}")

    return state