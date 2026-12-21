"""DockerKub API: safe scaffold; no claim of Kubernetes compliance."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pathlib import Path
import os, json, time, uuid

app = FastAPI(title="DockerKub LAB Control", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=[], allow_methods=["GET", "POST"], allow_headers=["*"])
DATA = Path(os.environ.get("STATE_DIR", "/data"))
DATA.mkdir(parents=True, exist_ok=True)
STATE = DATA / "jobs.json"
ONEC_URL = os.environ.get("ONEC_PUBLICATION_URL", "")
NODES = ["docker-2", "docker-3"]

class JobRequest(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    node: str = Field(pattern=r"^(docker-2|docker-3)$")

def load():
    if not STATE.exists(): return []
    try: return json.loads(STATE.read_text(encoding="utf-8"))
    except (ValueError, OSError): return []

def save(items):
    tmp=STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(STATE)

@app.get("/api/health")
def health():
    return {"ok": True, "service": "dockerkub-control", "mode": "prototype"}

@app.get("/api/status")
def status():
    items=load()
    return {"mode": "prototype", "node_count": len(NODES), "nodes": [{"name": n, "status": "not-connected", "pods": []} for n in NODES], "jobs": items[-20:], "one_c_url": ONEC_URL, "notes": "Real Podman/Kubernetes API not connected"}

@app.post("/api/jobs", status_code=201)
def create_job(job: JobRequest):
    # Records an experiment plan only; NEVER launches a Pod without runtime adapter.
    if job.node not in NODES: raise HTTPException(400, "unknown node")
    items=load()
    result={"id":str(uuid.uuid4()), "title":job.title, "node":job.node, "state":"draft", "created":int(time.time())}
    items.append(result); save(items)
    return result

@app.get("/api/jobs/{job_id}")
def get_job(job_id: str):
    for job in load():
        if job["id"] == job_id: return job
    raise HTTPException(404, "job not found")
