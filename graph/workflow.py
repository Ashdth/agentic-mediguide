from langgraph.graph import StateGraph, START, END
from services.location_service import find_nearby_doctors
from services.specialty_service import predict_specialty

from graph.state import HealthState

from ocr.gemini_ocr import extract_prescription


# ----------------------------
# Node 1 : Gemini OCR
# ----------------------------

def gemini_ocr_node(state):

    print("\n========== GEMINI OCR NODE ==========\n")

    result = extract_prescription(
        state["image_path"]
    )

    state["parsed_prescription"] = result

    print(result)

    return state



# ----------------------------
# Node 4 : Predict Specialty
# ----------------------------

def specialty_node(state):

    print("\n========== SPECIALTY NODE ==========\n")

    specialty = predict_specialty(
    state["parsed_prescription"]
)

    state["specialty"] = specialty

    print(f"Predicted Specialty : {specialty}")

    return state

# ----------------------------
# Node 5 : Find Nearby Doctors
# ----------------------------

def location_node(state):

    print("\n========== LOCATION NODE ==========\n")

    doctors = find_nearby_doctors(

        specialty=state["specialty"],

        latitude=state["user_lat"],

        longitude=state["user_lng"]

    )

    state["nearby_doctors"] = doctors

    print("Nearby Doctors:\n")

    for i, doctor in enumerate(doctors, 1):

        print(f"{i}. {doctor['name']}")
        print(f"Address : {doctor['address']}")
        print(f"Rating  : ⭐ {doctor['rating']}")
        print()

    return state


# ----------------------------
# Build Graph
# ----------------------------

builder = StateGraph(HealthState)

builder.add_node("gemini_ocr", gemini_ocr_node)
builder.add_node("specialty", specialty_node)
builder.add_node("location", location_node)

builder.add_edge(START, "gemini_ocr")
builder.add_edge("gemini_ocr", "specialty")
builder.add_edge("specialty", "location")
builder.add_edge("location", END)

workflow = builder.compile()