import os

from dotenv import load_dotenv
from google import genai

from graph.state import HealthState

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def followup_node(state: HealthState):

    print("\n========== FOLLOW-UP NODE ==========\n")

    prompt = f"""
You are an experienced physician.

Symptoms:

{state["symptoms"]}

Duration:

{state["duration"]}

Ask ONLY 2 important follow-up questions.

Do not answer the user's problem.

Only ask questions.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    question = response.text.strip()

    print(question)

    state["follow_up_question"] = question

    return state