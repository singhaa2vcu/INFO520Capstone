# Multi-Agent MCP System (Capstone)

## Overview
This project demonstrates a multi-agent system using the Model Context Protocol (MCP) to coordinate tasks between agents and backend tools in a distributed architecture.

The system simulates an internship/job assistant where agents collaborate to process user requests and interact with backend services.

---

## Architecture

The system consists of the following components:

- **User**
  - Sends a request (e.g., "Find remote data internships")

- **Supervisor Agent (Orchestrator)**
  - Receives the request
  - Performs prompt-based routing
  - Delegates tasks to the appropriate agent

- **Career Specialist Agent**
  - Handles job-related tasks
  - Calls MCP tools to retrieve or update data

- **MCP Server (FastAPI on Cloud Run)**
  - Executes backend tools
  - Maintains structured communication via MCP concepts

- **Tools**
  - `fetch_jobs` → returns job listings
  - `sync_pipeline` → updates internship pipeline data

---

## How It Works

1. User sends a request
2. Supervisor Agent analyzes the request
3. Prompt-based routing determines which agent should handle the task
4. Task is passed via **Agent-to-Agent (A2A) communication**
5. Career Specialist Agent calls MCP tools
6. MCP Server executes the request (conceptually via JSON-RPC over SSE)
7. Results are returned to the user

---

## Endpoints

- `/supervisor`
  - Entry point for user requests (handled by orchestrator)

- `/fetch_jobs`
  - Returns job/internship listings

- `/sync_pipeline`
  - Adds or retrieves internship pipeline data

- `/trace`
  - Displays system logs showing request flow across agents and MCP

---

## Deployment

- Built using **FastAPI**
- Containerized with **Docker**
- Deployed on **Google Cloud Run**

---

## How to Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Cloud Deployment

```bash
gcloud run deploy acc-api --source . --region us-central1 --allow-unauthenticated
```
