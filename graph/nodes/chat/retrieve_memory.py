from graph.state import HealthState


def retrieve_memory_node(state: HealthState):

    print("\n========== MEMORY NODE ==========\n")

    # Initialize conversation if it doesn't exist
    if "messages" not in state:
        state["messages"] = []

    # Save current user message
    state["messages"].append(
        {
            "role": "user",
            "content": state["user_input"]
        }
    )

    print("Conversation History:\n")

    for message in state["messages"]:
        print(f"{message['role']} : {message['content']}")

    return state