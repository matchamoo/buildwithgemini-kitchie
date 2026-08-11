"""Script to create a Vertex AI Memory Bank instance for BossModeAI."""

import os
import vertexai

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "qwiklabs-gcp-03-5be49c20b206")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")

print(f"Creating BossModeAI Memory Bank in Project: {PROJECT_ID}, Location: {LOCATION}...")
client = vertexai.Client(project=PROJECT_ID, location=LOCATION)

# Create managed Memory Bank instance
memory_bank = client.agent_engines.create()

resource_name = memory_bank.api_resource.name
memory_bank_id = resource_name.split("/")[-1]

print("\n--- BossModeAI Memory Bank Created Successfully ---")
print("Resource Name:", resource_name)
print("MEMORY_BANK_ID:", memory_bank_id)

with open(".memory_bank_id", "w") as f:
    f.write(memory_bank_id)
