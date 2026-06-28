from datetime import datetime, timedelta
from app.services.gemini import chat_with_gemini

SCHEDULER_PROMPT = """You are a scheduling assistant. Given tasks and available time slots, 
create an optimal schedule. Consider:
- Task priority (high tasks first)
- Realistic work blocks (no more than 2 hours continuous)
- Breaks between tasks
- Deadline proximity

Provide a human-readable schedule."""


def schedule_tasks(user_id: str, tasks: list) -> str:
    if not tasks:
        return "You don't have any tasks to schedule. Tell me what you need to accomplish!"

    pending = [t for t in tasks if t.get("status") != "completed"]
    if not pending:
        return "All your tasks are completed! Great job! 🎉"

    task_summary = "\n".join(
        f"- {t['title']} (Priority: {t.get('priority', 'medium')}, "
        f"Duration: {t.get('duration_min', 60)} min, "
        f"Deadline: {t.get('deadline', 'none')})"
        for t in pending
    )

    now = datetime.now()
    prompt = f"""Current time: {now.strftime('%A, %B %d %Y, %I:%M %p')}

Tasks to schedule:
{task_summary}

Create an optimal schedule for these tasks starting from now. 
Assume working hours are 9am-9pm. Format it nicely."""

    return chat_with_gemini(prompt, system_instruction=SCHEDULER_PROMPT)
