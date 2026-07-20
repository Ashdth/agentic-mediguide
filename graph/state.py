from typing import TypedDict


class HealthState(TypedDict, total=False):

    # ----------------------------
    # Request
    # ----------------------------

    request_type: str

    # ----------------------------
    # Prescription
    # ----------------------------

    image_path: str
    parsed_prescription: dict

    # ----------------------------
    # Chat
    # ----------------------------

    user_input: str
    messages: list
    memory: list

    # ----------------------------
    # Medical Analysis
    # ----------------------------

    symptoms: list[str]
    duration: str
    mood: str
    severity: str

    # ----------------------------
    # Follow-up
    # ----------------------------

    needs_followup: bool
    follow_up_question: str

    # ----------------------------
    # Doctor Recommendation
    # ----------------------------

    specialty: str

    user_lat: float
    user_lng: float

    nearby_doctors: list

    # ----------------------------
    # Final Response
    # ----------------------------

    final_response: str

    # ----------------------------
    # User
    # ----------------------------

    patient_id: str