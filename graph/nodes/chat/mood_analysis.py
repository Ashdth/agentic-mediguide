import os
import json

from dotenv import load_dotenv
from google import genai

from graph.state import HealthState

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def mood_analysis_node(state: HealthState):

    print("\n========== MOOD ANALYSIS NODE ==========\n")

    prompt = f"""
You are a medical AI assistant.

Analyze the user's message.

Return ONLY JSON.

Example:

{{
    "mood":"Anxious"
}}

Possible moods:

- Calm
- Neutral
- Happy
- Sad
- Anxious
- Frustrated
- Angry
- Fearful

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

        state["mood"] = result["mood"]

    except Exception:

        print(text)

        state["mood"] = "Neutral"

    print(f"Mood : {state['mood']}")

    return state