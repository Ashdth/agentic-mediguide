from graph.state import HealthState


def request_router_node(state: HealthState):

    print("\n========== REQUEST ROUTER NODE ==========\n")

    has_image = bool(state.get("image_path"))
    has_text = bool(state.get("user_input"))

    if has_image and has_text:
        state["request_type"] = "both"

    elif has_image:
        state["request_type"] = "prescription"

    else:
        state["request_type"] = "chat"

    print(f"Request Type : {state['request_type']}")

    return state