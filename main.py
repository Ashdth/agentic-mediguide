from fastapi import FastAPI

app = FastAPI(
    title="MediGuide AI",
    description="Agentic AI Healthcare Assistant",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to MediGuide AI 🚑"
    }


@app.get("/health")
def health():
    return {
        "status": "running"
    }