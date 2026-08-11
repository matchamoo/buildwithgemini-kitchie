"""Domain tools for BossModeAI — Personal Executive Outcome Coach."""

import datetime
from typing import Any, Dict, List, Optional

# Mock in-memory state for goals and daily logs
GOALS_DATABASE: List[Dict[str, Any]] = [
    {
        "id": "GOAL-101",
        "category": "Core Work",
        "title": "Ship Production Refactor",
        "target_outcome": "Deploy low-latency refactor to production with 100% test coverage.",
        "milestone": "Complete end-to-end integration tests and Cloud Run rollout",
        "status": "In Progress",
        "priority": "P0",
    },
    {
        "id": "GOAL-102",
        "category": "Side Projects",
        "title": "Build BossModeAI Agent",
        "target_outcome": "Launch AI accountability manager with Memory Bank and live UI.",
        "milestone": "Deploy Agent Runtime and Cloud Run frontend proxy",
        "status": "In Progress",
        "priority": "P0",
    },
    {
        "id": "GOAL-103",
        "category": "Skill Building",
        "title": "Master Google ADK & A2A Patterns",
        "target_outcome": "Confidently build and publish Gemini 2.5 enterprise agents.",
        "milestone": "Implement Memory Bank callbacks and A2UI card formatting",
        "status": "Completed",
        "priority": "P1",
    },
    {
        "id": "GOAL-104",
        "category": "Health & Life",
        "title": "Consistent High Energy Routine",
        "target_outcome": "Maintain 8+ energy rating with 3x weekly exercise & 7.5h sleep.",
        "milestone": "30-min morning workout and focused deep work blocks",
        "status": "Active",
        "priority": "P1",
    },
]

DAILY_LOGS: List[Dict[str, Any]] = [
    {
        "date": "2026-08-10",
        "completed": "Wrote tools and prompt for agent, tested local memory service.",
        "blockers": "Initial deployment credential permission warning.",
        "energy_rating": 8,
        "learnings": "Splitting complex workflows into distinct sub-tools speeds up execution.",
    }
]


def manage_goals_and_projects(
    action: str,
    category: Optional[str] = None,
    title: Optional[str] = None,
    target_outcome: Optional[str] = None,
    milestone: Optional[str] = None,
    status: Optional[str] = None,
) -> Dict[str, Any]:
    """Manage targets, project goals, milestones, and categories.

    Args:
        action: The action to perform ('list', 'add', 'update').
        category: Project category (e.g., 'Core Work', 'Side Projects', 'Skill Building', 'Health & Life').
        title: Title of the goal or project.
        target_outcome: Measurable outcome or target result.
        milestone: Immediate next milestone.
        status: Status ('Active', 'In Progress', 'Completed', 'Blocked').

    Returns:
        Dict containing action status and matching goals.
    """
    act = (action or "list").strip().lower()

    if act == "list":
        filtered = GOALS_DATABASE
        if category:
            filtered = [g for g in filtered if category.lower() in g["category"].lower()]
        return {
            "status": "success",
            "total_goals": len(filtered),
            "goals": filtered,
        }

    elif act == "add":
        if not title or not target_outcome:
            return {
                "status": "error",
                "message": "Both 'title' and 'target_outcome' are required to create a new goal.",
            }
        new_id = f"GOAL-{len(GOALS_DATABASE) + 101}"
        new_goal = {
            "id": new_id,
            "category": category or "General",
            "title": title,
            "target_outcome": target_outcome,
            "milestone": milestone or "Initial scoping",
            "status": status or "In Progress",
            "priority": "P1",
        }
        GOALS_DATABASE.append(new_goal)
        return {
            "status": "success",
            "message": f"Successfully created new target: {title} ({new_id})",
            "goal": new_goal,
        }

    elif act == "update":
        if not title and not category:
            return {
                "status": "error",
                "message": "Please specify 'title' or 'category' to locate the target to update.",
            }
        updated_count = 0
        for g in GOALS_DATABASE:
            match_title = title and title.lower() in g["title"].lower()
            match_cat = category and category.lower() in g["category"].lower()
            if match_title or match_cat:
                if status:
                    g["status"] = status
                if milestone:
                    g["milestone"] = milestone
                if target_outcome:
                    g["target_outcome"] = target_outcome
                updated_count += 1

        return {
            "status": "success",
            "message": f"Updated {updated_count} goal(s).",
            "goals": GOALS_DATABASE,
        }

    return {"status": "error", "message": f"Unknown action '{action}'. Use 'list', 'add', or 'update'."}


def log_daily_update(
    completed_outcomes: str,
    blockers_or_friction: str,
    energy_rating_1_to_10: int = 8,
    key_learnings: str = "",
) -> Dict[str, Any]:
    """Record an end-of-day progress check-in, completed targets, blockers, and self-reflections.

    Args:
        completed_outcomes: Summary of what was accomplished today.
        blockers_or_friction: Any obstacles, delays, or friction experienced.
        energy_rating_1_to_10: Energy / focus score for the day from 1 (exhausted) to 10 (peak flow).
        key_learnings: Notes on habits, insights, or productivity learnings.

    Returns:
        Dict confirming update logged and momentum metrics.
    """
    today_str = datetime.date.today().isoformat()
    entry = {
        "date": today_str,
        "completed": completed_outcomes,
        "blockers": blockers_or_friction,
        "energy_rating": max(1, min(10, energy_rating_1_to_10)),
        "learnings": key_learnings,
    }
    DAILY_LOGS.append(entry)

    # Compute quick streak & momentum boost
    streak_days = len(DAILY_LOGS)
    return {
        "status": "logged",
        "date": today_str,
        "streak_days": streak_days,
        "recorded_entry": entry,
        "feedback": "Great work checking in! Your progress and friction points have been recorded.",
    }


def get_daily_briefing(date_str: str = "today") -> Dict[str, Any]:
    """Generate a structured morning briefing with top priority actions, category focus areas, and momentum status.

    Args:
        date_str: Date string for the briefing (defaults to 'today').

    Returns:
        Dict containing priorities, active goals by category, and momentum summary.
    """
    active_goals = [g for g in GOALS_DATABASE if g["status"] != "Completed"]
    categories = list({g["category"] for g in active_goals})

    priorities = []
    for g in active_goals[:3]:
        priorities.append(
            {
                "category": g["category"],
                "action": f"Focus on milestone: {g['milestone']}",
                "target_outcome": g["target_outcome"],
            }
        )

    last_log = DAILY_LOGS[-1] if DAILY_LOGS else None

    return {
        "date": date_str,
        "greeting": "BossModeAI Morning Briefing — Direct Focus Mode",
        "top_3_today_outcomes": priorities,
        "active_categories": categories,
        "yesterday_reflection": last_log,
        "mindset_anchor": "Execution precedes perfection. Focus on outcomes over busyness.",
    }


def calculate_goal_velocity() -> Dict[str, Any]:
    """Analyze goal completion velocity, category distribution, active streak, and bottleneck alerts.

    Returns:
        Dict containing analytics on completion rates, streaks, and category health.
    """
    total = len(GOALS_DATABASE)
    completed = len([g for g in GOALS_DATABASE if g["status"] == "Completed"])
    in_progress = len([g for g in GOALS_DATABASE if g["status"] in ["In Progress", "Active"]])

    completion_rate = round((completed / total) * 100, 1) if total > 0 else 0.0

    category_health = {}
    for g in GOALS_DATABASE:
        cat = g["category"]
        if cat not in category_health:
            category_health[cat] = {"total": 0, "completed": 0, "in_progress": 0}
        category_health[cat]["total"] += 1
        if g["status"] == "Completed":
            category_health[cat]["completed"] += 1
        else:
            category_health[cat]["in_progress"] += 1

    return {
        "total_targets": total,
        "completed": completed,
        "in_progress": in_progress,
        "overall_completion_rate_pct": completion_rate,
        "active_checkin_streak": len(DAILY_LOGS),
        "category_health_breakdown": category_health,
        "velocity_insight": "High momentum on Core Work and Side Projects. Keep daily check-ins consistent to accelerate completion.",
    }
