from fastapi import FastAPI, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import asyncio
import uuid

from agents.orchestrator import master_orchestrator

app = FastAPI(title="PRD Authoring MAS API")

app.mount("/ui", StaticFiles(directory="static", html=True), name="static")

# In-memory session store
SESSIONS = {}

@app.get("/")
async def root():
    return {
        "message": "Welcome to the PRD Authoring MAS API",
        "ui_url": "/ui/index.html",
        "docs_url": "/docs",
        "status": "online"
    }

class SessionCreateRequest(BaseModel):
    google_doc_url: str
    ref_docs: list[str] = []

async def run_agent_workflow(session_id: str, google_doc_url: str):
    SESSIONS[session_id]["status"] = "running"
    try:
        # Pass the Google Doc URL to the orchestrator to kick off the MAS pipeline
        response = await master_orchestrator.run_async(message=f"Write a PRD based on template: {google_doc_url}")
        SESSIONS[session_id]["status"] = "completed"
        SESSIONS[session_id]["prd_content"] = response.text
    except Exception as e:
        SESSIONS[session_id]["status"] = "error"
        SESSIONS[session_id]["error_msg"] = str(e)

@app.post("/sessions")
async def create_session(request: SessionCreateRequest, bg_tasks: BackgroundTasks):
    session_id = str(uuid.uuid4())
    SESSIONS[session_id] = {
        "status": "created",
        "google_doc_url": request.google_doc_url,
        "ref_docs": request.ref_docs,
        "agent": "structure_agent",
        "prd_content": ""
    }
    bg_tasks.add_task(run_agent_workflow, session_id, request.google_doc_url)
    return {"session_id": session_id, "status": "created"}

@app.get("/sessions/{session_id}/stream")
async def stream_session(session_id: str):
    return {"message": "Streaming endpoint (implement with SSE)"}

@app.get("/sessions/{session_id}/status")
async def get_status(session_id: str):
    if session_id not in SESSIONS:
        return {"detail": "Session not found", "status": "error"}
    return SESSIONS[session_id]

@app.post("/sessions/{session_id}/approve")
async def approve_step(session_id: str):
    return {"status": "approved"}

@app.get("/sessions/{session_id}/prd")
async def get_prd(session_id: str):
    if session_id not in SESSIONS:
        return {"detail": "Session not found"}
    return {"content": SESSIONS[session_id].get("prd_content", "# PRD Content Pending")}

@app.post("/sessions/{session_id}/export")
async def export_prd(session_id: str):
    return {"status": "exported to Google Docs"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
