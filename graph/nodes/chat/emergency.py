from graph.state import HealthState


def emergency_node(state: HealthState):

    print("\n========== EMERGENCY NODE ==========\n")

    response = """
Your symptoms indicate a potential medical emergency.

Please seek immediate medical attention.

• Call your local emergency services.
• Visit the nearest emergency department immediately.
• Do not delay treatment.
• If possible, have someone accompany you.

This chatbot cannot replace emergency medical care.
"""

    print(response)

    state["final_response"] = response

    state["messages"].append(
        {
            "role": "assistant",
            "content": response
        }
    )

    return state