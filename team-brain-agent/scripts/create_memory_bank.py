# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import vertexai

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "qwiklabs-gcp-03-5be49c20b206")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")

print(f"Creating Memory Bank instance in Project: {PROJECT_ID}, Location: {LOCATION}...")
client = vertexai.Client(project=PROJECT_ID, location=LOCATION)

# Create managed Memory Bank instance
memory_bank = client.agent_engines.create()

resource_name = memory_bank.api_resource.name
memory_bank_id = resource_name.split("/")[-1]

print("\n--- Memory Bank Created Successfully ---")
print("Resource Name:", resource_name)
print("MEMORY_BANK_ID:", memory_bank_id)

# Save ID to a local file for reference
with open(".memory_bank_id", "w") as f:
    f.write(memory_bank_id)
