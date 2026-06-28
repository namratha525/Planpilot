from app.services.gemini import chat_with_gemini_json, chat_with_gemini
from app.agents.planner import create_plan
from app.agents.scheduler import schedule_tasks
from app.agents.prioritizer import get_next_task
from app.agents.nudger import generate_nudge

SYSTEM_PROMPT = """You are an AI orchestrator for a productivity app called "Last-Minute Life Saver".
Analyze the user's message and decide which action to take.

Respond with JSON:
{
  "intent": "create_plan" | "schedule" | "get_priority" | "add_task" | "replan" | "general_chat" | "get_nudge",
  "extracted_data": {
    "title": "task/goal title if mentioned",
    "deadline": "ISO date string if mentioned, or null",
    "description": "any extra context"
  }
}

- "create_plan": user wants to accomplish a goal/task with a deadline
- "schedule": user wants to schedule/book time for tasks
- "get_priority": user asks "what should I do now?" or similar
- "add_task": user wants to add a quick task
- "replan": user missed something or wants to reschedule
- "get_nudge": user wants motivation or a reminder
- "general_chat": anything else (greetings, questions about the app)
"""


async def orchestrate(message: str, user_id: str, tasks: list = None) -> dict:
    classification = chat_with_gemini_json(
        f"User message: {message}", system_instruction=SYSTEM_PROMPT
    )
    intent = classification.get("intent", "general_chat")
    data = classification.get("extracted_data", {})

    if intent == "create_plan":
        plan = create_plan(data.get("title", message), data.get("deadline"))
        return {"response": format_plan(plan), "plan": plan, "intent": intent}

    elif intent == "schedule":
        result = schedule_tasks(user_id, tasks or [])
        return {"response": result, "intent": intent}

    elif intent == "get_priority":
        suggestion = get_next_task(tasks or [])
        return {"response": suggestion, "intent": intent}

    elif intent == "add_task":
        return {"response": f"Got it! I'll add '{data.get('title', message)}' to your tasks.", "task_data": data, "intent": intent}

    elif intent == "replan":
        plan = create_plan(data.get("title", "remaining tasks"), data.get("deadline"))
        return {"response": f"Let me replan for you.\n\n{format_plan(plan)}", "plan": plan, "intent": intent}

    elif intent == "get_nudge":
        nudge = generate_nudge(tasks or [])
        return {"response": nudge, "intent": intent}

    else:
        response = chat_with_gemini(
            message,
            system_instruction="You are a friendly productivity assistant called 'Last-Minute Life Saver'. Be concise, helpful, and encouraging."
        )
        return {"response": response, "intent": intent}


def format_plan(plan: list) -> str:
    if not plan:
        return "I couldn't generate a plan. Could you give me more details?"
    lines = ["Here's your plan:\n"]
    for i, task in enumerate(plan, 1):
        lines.append(f"{i}. **{task['task']}** — {task['duration_min']} min (Priority: {task['priority']})")
    lines.append("\nWant me to schedule these into your calendar?")
    return "\n".join(lines)
