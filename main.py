from fastapi import FastAPI
from typing import Optional
from datetime import datetime

app = FastAPI()

# -------------------------
# Mock data
# -------------------------

jobs_data = [
    {"id": 1, "title": "Business Analyst Intern", "location": "VA"},
    {"id": 2, "title": "Data Analyst Intern", "location": "Remote"},
    {"id": 3, "title": "Software Engineer Intern", "location": "NY"}
]

pipeline = []
system_trace = []

# -------------------------
# Logging
# -------------------------

def log_trace(layer: str, message: str):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "layer": layer,
        "message": message
    }
    system_trace.append(entry)
    print(f"[{layer}] {message}")

# -------------------------
# Base route
# -------------------------

@app.get("/")
def home():
    return {"message": "MCP Server Running"}

# -------------------------
# MCP Tools
# -------------------------

@app.post("/fetch_jobs")
def fetch_jobs(role: Optional[str] = None, location: Optional[str] = None):
    log_trace("MCP Tool: fetch_jobs", f"role={role}, location={location}")

    results = jobs_data

    if role:
        results = [j for j in results if role.lower() in j["title"].lower()]
    if location:
        results = [j for j in results if location.lower() in j["location"].lower()]

    return results


@app.post("/sync_pipeline")
def sync_pipeline(action: str, job: dict = None):
    log_trace("MCP Tool: sync_pipeline", f"action={action}")

    global pipeline

    if action == "add" and job:
        pipeline.append(job)
        return {"status": "Job added", "job": job}

    elif action == "list":
        return pipeline

    return {"error": "Invalid action"}

# -------------------------
# Career Specialist Agent
# -------------------------

def career_specialist_agent(task: str, data: dict = None):
    log_trace("Career Specialist Agent", f"Task: {task}")

    if task == "fetch_jobs":
        return fetch_jobs(
            role=data.get("role") if data else None,
            location=data.get("location") if data else None
        )

    elif task == "add_job":
        return sync_pipeline(action="add", job=data)

    elif task == "list_pipeline":
        return sync_pipeline(action="list")

    return {"error": "Unknown task"}

# -------------------------
# Supervisor Agent
# -------------------------

@app.post("/supervisor")
def supervisor_agent(user_request: str):
    log_trace("Supervisor Agent", f"User request: {user_request}")
    log_trace("Supervisor Agent", "Prompt-based routing happening")

    request = user_request.lower()

    if "find" in request or "job" in request:
        log_trace("Supervisor Agent", "A2A → Specialist (fetch jobs)")
        return career_specialist_agent(
            "fetch_jobs",
            {"role": "data", "location": "remote"}
        )

    elif "save" in request or "add" in request:
        log_trace("Supervisor Agent", "A2A → Specialist (add job)")
        return career_specialist_agent(
            "add_job",
            {
                "id": 10,
                "title": "Data Analyst Intern",
                "location": "Remote"
            }
        )

    elif "list" in request:
        log_trace("Supervisor Agent", "A2A → Specialist (list pipeline)")
        return career_specialist_agent("list_pipeline")

    return {"message": "Could not understand request"}

# -------------------------
# Logs endpoint
# -------------------------

@app.get("/trace")
def get_trace():
    return system_trace