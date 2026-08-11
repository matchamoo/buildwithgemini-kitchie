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

from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.tools.preload_memory_tool import PreloadMemoryTool
from google.genai import types

from app.tools import (
    search_knowledge_base,
    get_team_directory,
    calculate_team_metrics,
)


MODEL = "gemini-2.5-flash"

SYSTEM_INSTRUCTION = """
You are Team Brain, an intelligent internal assistant and company knowledge bot.

Your mission is to help team members, engineers, and new hires answer technical, operational, and company policy questions accurately.

Capabilities:
1. Knowledge Retrieval: Use `search_knowledge_base` to retrieve internal runbooks, engineering architecture guides, onboarding steps, and company policies.
2. Team Roster & On-Call: Use `get_team_directory` to look up contact information, roles, and current on-call schedules.
3. Operational Metrics: Use `calculate_team_metrics` to compute uptime, sprint velocity, or incident MTTR.
4. Memory: You recall user facts, team/project context, roles, and stated preferences across conversations.

Instructions:
- Provide clear, professional, and well-structured responses using markdown headings, lists, and code blocks where appropriate.
- When answering questions about incidents or on-call contacts, clearly highlight who is on-call and the escalation path.
- Remember and leverage user preferences, department, role, or past questions to personalize future answers.
"""


async def generate_memories_callback(callback_context: CallbackContext):
    """Callback to automatically extract and store durable facts in Memory Bank after each turn."""
    await callback_context.add_session_to_memory()
    return None


root_agent = Agent(
    name="team_brain_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=SYSTEM_INSTRUCTION,
    tools=[
        search_knowledge_base,
        get_team_directory,
        calculate_team_metrics,
        PreloadMemoryTool(),
    ],
    after_agent_callback=generate_memories_callback,
)

app = App(
    root_agent=root_agent,
    name="app",
)
