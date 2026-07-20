import os

from dotenv import load_dotenv
from google import genai

from graph.state import HealthState

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_response_node(state: HealthState):

    print("\n========== RESPONSE NODE ==========\n")

    conversation = ""

    for message in state["messages"]:
        conversation += f"{message['role']}: {message['content']}\n"

    prompt = f"""
You are an experienced medical assistant.

You have already received structured analysis from previous AI modules.

DO NOT perform symptom extraction or severity analysis again.

Instead, use the structured information below to answer naturally.

Conversation:
{conversation}

Mood:
{state.get("mood", "Unknown")}

Symptoms:
{state.get("symptoms", [])}

Duration:
{state.get("duration", "Unknown")}

Severity:
{state.get("severity", "Unknown")}

Instructions:

1. Answer naturally.
2. Be empathetic.
3. Explain what the severity means.
4. Suggest appropriate next steps.
5. If severity is Emergency,
   strongly advise immediate medical attention.
6. If severity is Low or Medium,
   ask useful follow-up questions if needed.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    answer = response.text.strip()

    print(answer)

    state["messages"].append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    state["final_response"] = answer

    return state