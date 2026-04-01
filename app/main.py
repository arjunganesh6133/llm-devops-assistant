from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import os
from dotenv import load_dotenv
from app.prompts import build_prompt

load_dotenv()

app = FastAPI(
    title="LLM DevOps Assistant",
    description="Analyzes Jenkins build logs using a local LLM via Ollama",
    version="1.0.0"
)

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")


class LogRequest(BaseModel):
    log: str
    job_name: str


class AnalysisResponse(BaseModel):
    job_name: str
    summary: str
    model_used: str


@app.get("/health")
async def health_check():
    return {"status": "ok", "model": OLLAMA_MODEL}


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_log(req: LogRequest):
    if not req.log.strip():
        raise HTTPException(status_code=400, detail="Log content cannot be empty")

    prompt = build_prompt(req.job_name, req.log)

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama. Make sure 'ollama serve' is running."
        )
    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="Ollama took too long to respond. Try a smaller model."
        )

    result = response.json()

    return AnalysisResponse(
        job_name=req.job_name,
        summary=result["response"],
        model_used=OLLAMA_MODEL
    )