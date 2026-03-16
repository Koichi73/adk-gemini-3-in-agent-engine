# Run Gemini 3 Series on ADK + Agent Engine

A sample project for deploying ADK agents with Gemini 3 series models (e.g., `gemini-3-flash-preview`) to Agent Engine.

To use Gemini 3 series on Agent Engine, you need to pass the environment variable `GOOGLE_CLOUD_LOCATION=global`. This repository demonstrates two ways to do that.

## Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- Google Cloud project with Vertex AI API enabled
- GCS bucket for staging

## Setup

```bash
cp .env.example .env
# Edit .env and set GOOGLE_CLOUD_PROJECT, BUCKET_NAME
```

```bash
uv sync
```

## Deployment

### Option 1: Shell script (`adk deploy` CLI)

Pass the path to a `.env` file containing `GOOGLE_CLOUD_LOCATION=global` via the `--env_file` option of `adk deploy agent_engine`.

```bash
bash deploy.sh
```

```bash
# Relevant part of deploy.sh
uv run adk deploy agent_engine \
        --project=$PROJECT_ID \
        --region=$LOCATION_ID \
        --env_file=$ENV_FILE \    # ← path to .env file containing GOOGLE_CLOUD_LOCATION=global
        --display_name="Greeting Agent" \
        sample_agent
```

### Option 2: Python script

Pass `env_vars` directly to `agent_engines.create()`.

```bash
uv run deploy.py
```

```python
# Relevant part of deploy.py
remote_agent = agent_engines.create(
    agent_engine=root_agent,
    display_name="Greeting Agent",
    requirements=[...],
    env_vars = {
        "GOOGLE_CLOUD_LOCATION": "global",  # ← specify here
    },
)
```

## Sample Agent

A minimal agent definition is in `sample_agent/agent.py`.

```python
from google.adk.agents.llm_agent import Agent

MODEL = "gemini-3-flash-preview"

root_agent = Agent(
    model=MODEL,
    name='root_agent',
    description="greeting",
    instruction="Please greet me cheerfully.",
)
```
