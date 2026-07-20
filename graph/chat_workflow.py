from langgraph.graph import StateGraph, START, END

from graph.state import HealthState

from graph.nodes.chat.retrieve_memory import retrieve_memory_node
from graph.nodes.chat.mood_analysis import mood_analysis_node
from graph.nodes.chat.symptom_analysis import symptom_analysis_node
from graph.nodes.chat.severity import severity_node
from graph.nodes.chat.followup import followup_node
from graph.nodes.chat.emergency import emergency_node
from graph.nodes.chat.generate_response import generate_response_node

from graph.router import severity_router

from memory.checkpointer import checkpointer


builder = StateGraph(HealthState)

# -------------------------------------------------
# Add Nodes
# -------------------------------------------------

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

# -------------------------------------------------
# Build Graph
# -------------------------------------------------

builder.add_edge(
    START,
    "memory"
)

builder.add_edge(
    "memory",
    "mood"
)

builder.add_edge(
    "mood",
    "symptom"
)

builder.add_edge(
    "symptom",
    "severity"
)

# -------------------------------
# Conditional Routing
# -------------------------------

builder.add_conditional_edges(
    "severity",
    severity_router,
    {
        "emergency": "emergency",
        "followup": "followup"
    }
)

# -------------------------------
# Emergency Path
# -------------------------------

builder.add_edge(
    "emergency",
    END
)

# -------------------------------
# Normal Path
# -------------------------------

builder.add_edge(
    "followup",
    "response"
)

builder.add_edge(
    "response",
    END
)

# -------------------------------------------------
# Compile Graph
# -------------------------------------------------

chatbot = builder.compile(
    checkpointer=checkpointer
)