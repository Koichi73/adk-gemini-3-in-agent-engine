#!/bin/bash

# Load .env                                                                
if [ -f "$(dirname "$0")/.env" ]; then                                                       
    export $(grep -v '^#' "$(dirname "$0")/.env" | xargs)                                      
fi

PROJECT_ID=${GOOGLE_CLOUD_PROJECT:-my-project-id}
LOCATION_ID=us-central1
ENV_FILE=<Path to the .env file containing `GOOGLE_CLOUD_LOCATION=global`>

uv run adk deploy agent_engine \
        --project=$PROJECT_ID \
        --region=$LOCATION_ID \
        --env_file=$ENV_FILE \
        --display_name="Greeting Agent" \
        sample_agent
