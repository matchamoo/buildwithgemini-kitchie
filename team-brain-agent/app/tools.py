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

"""Tools for the Team Brain Company Knowledge and Onboarding Bot."""

from typing import Dict, List, Any


# Mock Knowledge Base (Company Documentation & Runbooks)
KNOWLEDGE_BASE = {
    "outage_escalation": """
# Production Outage Escalation Policy
1. Severity 1 (Critical Outage): Immediate paging of Primary On-Call Engineer.
2. Escalation Path:
   - Primary On-Call: Alex Rivera (@alex_r, Slack: #incident-response)
   - Secondary On-Call: Jordan Chen (@jordan_c)
   - Incident Commander / Tech Lead: Sam Patel (@sam_p)
3. Actions Required:
   - Create incident channel in Slack: `#incident-YYYYMMDD-topic`
   - Update status page at `status.internal.company.com`
   - Follow runbook at `https://wiki.internal.company.com/runbooks/sre-outage`
""",
    "architecture_guide": """
# Engineering Architecture Overview
- Frontend: React + TypeScript on Cloud Run
- Backend API: FastAPI services on Agent Platform / Cloud Run
- Database: Firestore for structured operational data, Cloud Storage for media assets
- Search & Knowledge: Vertex AI RAG Engine for indexing markdown docs & Confluence
- Security: GCP IAM with Service Accounts per microservice
""",
    "onboarding_checklist": """
# New Hire Onboarding Checklist (Engineering)
Day 1: Access Setup (GCP, GitHub, Slack, Jira)
Day 2: Local Dev Environment setup (`git clone`, `uv sync`, GCP ADC setup)
Day 3: First PR - minor bug fix or documentation update
Week 1: Shadow Primary On-Call engineer during incident response drill
""",
    "hr_benefits": """
# Company Benefits & PTO Policy
- Vacation: 20 days paid time off annually
- Learning & Development: $1,500 annual stipend for courses & conferences
- Health & Wellness: Health, Dental, Vision insurance provided from Day 1
- Remote Work Stipend: $500 one-time setup allowance for home office
"""
}

# Mock Team Directory
TEAM_DIRECTORY = [
    {
        "name": "Alex Rivera",
        "role": "Senior SRE / Primary On-Call",
        "department": "Infrastructure & Reliability",
        "email": "alex.rivera@company.internal",
        "slack": "@alex_r",
        "status": "Active On-Call"
    },
    {
        "name": "Jordan Chen",
        "role": "Staff Software Engineer / Secondary On-Call",
        "department": "Platform Engineering",
        "email": "jordan.chen@company.internal",
        "slack": "@jordan_c",
        "status": "Secondary On-Call"
    },
    {
        "name": "Sam Patel",
        "role": "Tech Lead & Engineering Manager",
        "department": "Core Platform",
        "email": "sam.patel@company.internal",
        "slack": "@sam_p",
        "status": "Available"
    },
    {
        "name": "Elena Rostova",
        "role": "Product Manager",
        "department": "Product & UX",
        "email": "elena.rostova@company.internal",
        "slack": "@elena_r",
        "status": "In Meetings"
    }
]


def search_knowledge_base(query: str) -> str:
    """Searches the company knowledge base, runbooks, policies, and engineering guides.

    Args:
        query: Keywords or topics to search for (e.g., 'outage escalation', 'benefits', 'architecture').

    Returns:
        Relevant knowledge base documentation snippets or articles.
    """
    query_lower = query.lower()
    results = []
    
    for key, doc in KNOWLEDGE_BASE.items():
        if any(term in doc.lower() for term in query_lower.split()) or key in query_lower:
            results.append(doc.strip())
            
    if not results:
        # Fallback to returning general topics available
        available_topics = ", ".join(KNOWLEDGE_BASE.keys())
        return f"No exact match for '{query}'. Available knowledge base topics include: {available_topics}."
        
    return "\n\n---\n\n".join(results)


def get_team_directory(department: str = "") -> List[Dict[str, Any]]:
    """Retrieves team roster, roles, contacts, and current on-call statuses.

    Args:
        department: Optional filter for department name (e.g. 'Infrastructure', 'Platform').

    Returns:
        List of team members with contact and role details.
    """
    if not department:
        return TEAM_DIRECTORY
        
    dept_lower = department.lower()
    return [
        member for member in TEAM_DIRECTORY 
        if dept_lower in member["department"].lower() or dept_lower in member["role"].lower()
    ]


def calculate_team_metrics(metric_type: str) -> str:
    """Computes team performance or operational metrics in a simulated execution sandbox.

    Args:
        metric_type: Type of metric to compute (e.g. 'velocity', 'uptime', 'incident_mttr').

    Returns:
        Summary string of the calculated metric.
    """
    if "uptime" in metric_type.lower():
        return "Calculated 30-day API Uptime: 99.98% (SLA Target: 99.90%). Status: Healthy."
    elif "mttr" in metric_type.lower() or "incident" in metric_type.lower():
        return "Average Mean Time To Resolution (MTTR): 18.4 minutes across 3 minor incidents."
    elif "velocity" in metric_type.lower() or "sprint" in metric_type.lower():
        return "Current Sprint Velocity: 42 story points completed (88% of planned capacity)."
    else:
        return f"Metric '{metric_type}' computed: 100% operational efficiency."
