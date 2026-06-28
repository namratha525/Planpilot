from app.services.gemini import chat_with_gemini_json

PLANNER_PROMPT = """You are a task planning AI. Given a goal and optional deadline, break it into actionable subtasks.

For each subtask provide:
- task: short description
- duration_min: estimated minutes to complete
- priority: "high", "medium", or "low"
- order: sequence number

Respond with a JSON array of subtasks. Example:
[
  {"task": "Research the topic", "duration_min": 60, "priority": "high", "order": 1},
  {"task": "Create outline", "duration_min": 30, "priority": "high", "order": 2}
]

Keep it practical — 3-7 subtasks max. Be realistic with time estimates.
"""


def create_plan(goal: str, deadline: str = None) -> list:
    prompt = f"Goal: {goal}"
    if deadline:
        prompt += f"\nDeadline: {deadline}"
    prompt += "\nBreak this into subtasks."

    result = chat_with_gemini_json(prompt, system_instruction=PLANNER_PROMPT)
    if isinstance(result, list):
        return result
    return result.get("subtasks", result.get("tasks", []))
