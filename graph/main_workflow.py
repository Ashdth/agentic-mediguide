from langgraph.graph import StateGraph, START, END

from graph.state import HealthState

# Router Node
from graph.nodes.common.request_router import request_router_node

# Chat Nodes
from graph.nodes.chat.retrieve_memory import retrieve_memory_node
from graph.nodes.chat.mood_analysis import mood_analysis_node
from graph.nodes.chat.symptom_analysis import symptom_analysis_node
from graph.nodes.chat.severity import severity_node
from graph.nodes.chat.followup import followup_node
from graph.nodes.chat.emergency import emergency_node
from graph.nodes.chat.generate_response import generate_response_node

# Prescription Nodes
from ocr.gemini_ocr import extract_prescription
from services.specialty_service import predict_specialty
from services.location_service import find_nearby_doctors

from graph.workflow import (
    gemini_ocr_node,
    specialty_node,
    location_node
)

from graph.router import (
    request_router,
    severity_router
)

from memory.checkpointer import checkpointer


builder = StateGraph(HealthState)

# ----------------------------
# Common
# ----------------------------

builder.add_node(
    "request_router",
    request_router_node
)

# ----------------------------
# Chat Nodes
# ----------------------------

builder.add_node(
    "memory",
    retrieve_memory_node
)

builder.add_node(
    "mood",
    mood_analysis_node
)

builder.add_node(
    "symptom",
    symptom_analysis_node
)

builder.add_node(
    "severity",
    severity_node
)

builder.add_node(
    "followup",
    followup_node
)

builder.add_node(
    "emergency",
    emergency_node
)

builder.add_node(
    "response",
    generate_response_node
)

# ----------------------------
# Prescription Nodes
# ----------------------------

builder.add_node(
    "gemini_ocr",
    gemini_ocr_node
)

builder.add_node(
    "specialty",
    specialty_node
)

builder.add_node(
    "location",
    location_node
)