# Project Brief: BossModeAI — Personal Executive Outcome Coach

## 🎯 Overview & Vision
**BossModeAI** is a proactive, outcome-driven personal AI manager and executive coach. It keeps you relentlessly focused on your targets and top-priority goals, helps you achieve outcomes faster, structures your daily focus, conducts end-of-day check-ins, and continuously learns your working habits to recommend optimal next actions across all project categories.

---

## 🚀 Key Features

1. **Morning Focus Briefing**:
   - Analyzes open goals, current deadlines, and recent momentum.
   - Prescribes the top 3 high-impact outcomes to achieve today across active categories (e.g., Core Work, Side Projects, Skill Building, Health & Life).

2. **Evening Accountability & Reflection**:
   - Collects end-of-day updates on completed tasks, partial progress, and blockers.
   - Reflects on what went well and what held you back.

3. **Continuous Habit & Strategy Adaptation (Cross-Session Memory)**:
   - Uses **Vertex AI Memory Bank** to store personal preferences, working styles, peak productivity hours, recurring bottlenecks, and long-term targets across conversations.

4. **Domain Tools**:
   - `manage_goals_and_projects`: Query or update project categories, targets, milestones, and status.
   - `log_daily_update`: Record daily task completions, blocker notes, and energy ratings.
   - `get_daily_briefing`: Generate structured morning priorities and schedule recommendations.
   - `calculate_goal_velocity`: Compute completion rates, category momentum metrics, and bottleneck alerts.

---

## 🛠 Tech Stack & Architecture
- **Framework**: ADK (Python) + Gemini 2.5 Flash (`gemini-3.6-flash`)
- **Long-Term Memory**: Vertex AI Memory Bank (`PreloadMemoryTool` + `generate_memories_callback`)
- **Backend Deployment**: Vertex AI Agent Runtime (`agent_runtime`)
- **Frontend UI**: Cloud Run with FastAPI proxy & A2UI card support
