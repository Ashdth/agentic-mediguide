from graph.state import HealthState


# ----------------------------
# Request Router
# ----------------------------

def request_router(state: HealthState):

    return state["request_type"]


# ----------------------------
# Severity Router
# ----------------------------

def severity_router(state: HealthState):

    if state["severity"] == "Emergency":
        return "emergency"

    return "followup"