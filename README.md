# LLM-Powered DevOps Assistant for CI/CD Automation

An AI-powered DevOps tool that automatically analyzes 
Jenkins build failures using a local LLM (Llama 3.2 
via Ollama) and generates structured failure reports.
-------------------------------------------------------------------------------------------------------------------------------------

## What it does
- Detects Jenkins pipeline failures automatically
- Captures build logs and sends them to a local LLM
- Returns root cause, severity, fix steps, and 
  estimated resolution time
- Runs 100% locally — no API key or internet needed
- -----------------------------------------------------------------------------------------------------------------------------------

## Tech Stack
- Jenkins — CI/CD pipeline
- FastAPI — middleware API service
- Ollama + Llama 3.2 — local LLM
- Python — core language
- Groovy — Jenkins pipeline script
- ------------------------------------------------------------------------------------------------------------------------------------

## Architecture
Jenkins failure → FastAPI (port 8000) → 
Ollama LLM → Analysis → Jenkins Console Output
--------------------------------------------------------------------------------------------------------------------------------------

## Sample Output
ROOT CAUSE: Missing docker-compose dependency
AFFECTED COMPONENT: docker-compose.yml
SEVERITY: CRITICAL
SUGGESTED FIX:
  Step 1: Update docker-compose.yml
  Step 2: Verify dependencies
  Step 3: Re-run pipeline
ESTIMATED FIX TIME: 30 minutes
--------------------------------------------------------------------------------------------------------------------------------------

## Setup
1. Install Ollama and pull llama3.2
2. Run FastAPI service
3. Configure Jenkins pipeline
4. See full guide in docs/

## Author
Arjun Ganesh
