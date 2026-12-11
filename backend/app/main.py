from fastapi import FastAPI

app = FastAPI(
    title="DevPilot AI",
    description="AI Incident Investigation Assistant",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to DevPilot AI",
        "status": "running",
    }
