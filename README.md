# ProviderFlow AI | Natural Language to SQL

An experimental healthcare-provider data query API using Gemini on Vertex AI, LangChain SQL agents, FastAPI and PostgreSQL on Google Cloud.

## Architecture

Question → FastAPI → LangChain SQL agent + Vertex AI Gemini → PostgreSQL / Cloud SQL → natural-language response.

## Project structure

- main.py — FastAPI health check and /query endpoint.
- migrate_data.py — SQLite-to-PostgreSQL migration utility.
- Dockerfile — container deployment.
- cloudbuild.yaml — Cloud Build, Artifact Registry and Cloud Run configuration.
- requirements.txt — Python dependencies.

## Setup

Create a virtual environment and install dependencies with pip install -r requirements.txt. Configure a GCP project, Vertex AI region, Cloud SQL instance, and a dedicated read-only database account. Supply the environment variables and secret values through your deployment platform, never source control. Run locally with uvicorn main:app --port 8000 after configuring connectivity.

## API example

POST /query with JSON: {"question":"How many providers are listed by specialty?"}

## Security and limitations

This prototype requires authenticated access, a read-only database role, query restrictions/timeouts, synthetic demo data, and evaluation of model-generated SQL before production use. Never expose real patient or confidential data. The existing deployment configuration and dependencies should be tested and hardened before any deployment. No live cloud deployment or accuracy benchmark has been independently verified.

