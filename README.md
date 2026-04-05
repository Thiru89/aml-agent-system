# 🛡️ AML Agent System

A lightweight anti-money-laundering (AML) investigation prototype built with:
- **FastAPI** for backend APIs
- **LangGraph** for workflow orchestration
- **Streamlit** for the analyst UI
- **Mock service adapters** for behavioral, network, and adverse-media risk signals

## 🗺️ System Architecture

![AML Agent System Architecture](docs/aml-agent-architecture.png)

> Save the architecture image as `docs/aml-agent-architecture.png` to render it in this README.

## 🚀 Quick Navigation

- [✨ Features](#-features)
- [🧱 Project Structure](#-project-structure)
- [⚙️ Prerequisites](#️-prerequisites)
- [📦 Installation](#-installation)
- [🔧 Configuration](#-configuration)
- [▶️ Run the Application](#️-run-the-application)
- [📡 API Reference](#-api-reference)
- [🧮 Risk Scoring](#-risk-scoring)
- [📝 Notes](#-notes)
- [🛠️ Troubleshooting](#️-troubleshooting)
- [🛣️ Next Improvements](#️-next-improvements)

## ✨ Features

- Multi-signal investigation flow (research, behavior, network)
- Weighted risk scoring model
- Decisioning (`AUTO_APPROVED` vs `REVIEW_REQUIRED`)
- Auto-generated SAR summary text
- Simple UI to trigger investigations

## 🧱 Project Structure

```text
agents/
  researcher.py      # adverse-media + sanctions signal
  behavioral.py      # behavioral risk signal
  network.py         # connected-accounts risk signal
api/
  main.py            # FastAPI app and endpoints
config/
  settings.py        # env/config (OPENAI_API_KEY, RISK_THRESHOLD)
llm/
  sar_generator.py   # SAR narrative generator
orchestrator/
  workflow.py        # LangGraph workflow
scoring/
  risk_model.py      # weighted risk formula
services/
  databricks_client.py # mock behavior data provider
  graph_client.py      # mock graph/network provider
  vector_db.py         # mock adverse-media provider
ui/
  app.py             # Streamlit frontend
requirements.txt
```

## ⚙️ Prerequisites

- Python 3.10+
- `pip`

## 📦 Installation

```bash
python -m venv .venv
```

### 🔐 Activate virtual environment

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.\.venv\Scripts\activate.bat
```

Then install dependencies:

```bash
pip install -r requirements.txt
```

## 🔧 Configuration

Set environment variables before running:

- `OPENAI_API_KEY` (currently optional in code, but recommended)
- `RISK_THRESHOLD` is configured in `config/settings.py` (default `0.7`)

PowerShell example:

```powershell
$env:OPENAI_API_KEY="your-key-here"
```

## ▶️ Run the Application

Run backend API (Terminal 1):

```bash
uvicorn api.main:api --reload --host 0.0.0.0 --port 8000
```

Run Streamlit UI (Terminal 2):

```bash
streamlit run ui/app.py
```

Open the UI in your browser and run an investigation.

## 📡 API Reference

### ✅ `GET /`
Health endpoint.

**Response**
```json
{"status":"running"}
```

### 🔎 `POST /investigate`
Runs the full investigation workflow.

**Request body**
```json
{
  "account_id": "123",
  "customer_name": "John Doe"
}
```

**Example response (shape)**
```json
{
  "research": {
    "sanctions_score": 0.0,
    "media_score": 0.61
  },
  "behavior": {
    "behavioral_risk": 0.74
  },
  "network": {
    "network_risk": 0.88,
    "linked_accounts": ["A123", "B456"]
  },
  "risk": 0.64,
  "status": "AUTO_APPROVED",
  "sar": "..."
}
```

## 🧮 Risk Scoring

Current weighted formula in `scoring/risk_model.py`:

- `0.4 * sanctions_score`
- `0.3 * behavioral_risk`
- `0.3 * network_risk`

Rounded to 2 decimals.

Decision threshold from `config/settings.py`:
- `risk > 0.7` => `REVIEW_REQUIRED`
- otherwise => `AUTO_APPROVED`

## 📝 Notes

- Service adapters in `services/` return randomized mock values for demo/testing.
- `media_score` is computed but not currently included in the weighted risk formula.

## 🛠️ Troubleshooting

- If UI can’t connect, ensure API is running at `http://localhost:8000`.
- If PowerShell blocks venv activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

- If app startup fails with a syntax error in `agents/researcher.py`, remove any stray trailing character at the end of the return block.

## 🛣️ Next Improvements

- Replace mock services with Databricks/graph/vector integrations
- Add request/response schemas via Pydantic models
- Add test suite for scoring and workflow decisions
- Include `media_score` in model if required by policy
