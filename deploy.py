import os
import vertexai
from vertexai import agent_engines
from dotenv import load_dotenv
from sample_agent.agent import root_agent

load_dotenv()

# Initialize Vertex AI
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION_ID = "us-central1"
BUCKET_NAME = os.getenv("BUCKET_NAME")

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION_ID,
    staging_bucket=f"gs://{BUCKET_NAME}",
)

# Deploy Agent Engine
remote_agent = agent_engines.create(
    agent_engine=root_agent,
    display_name="Greeting Agent",
    requirements=[
        "google-adk==1.27.1",
        "google-cloud-aiplatform==1.141.0",
        "google-genai==1.67.0",
    ],
    env_vars = {
        "GOOGLE_CLOUD_LOCATION": "global",
    },
)

print(f"Completed! Resource name: {remote_agent.resource_name}")
