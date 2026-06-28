from datetime import datetime
from app.services.gemini import chat_with_gemini


def get_next_task(tasks: list) -> str:
    if not tasks:
        return "You have no tasks right now. What are you working on? I can help you plan!"

    pending = [t for t in tasks if t.get("status") != "completed"]
    if not pending:
        return "All tasks done! You're on top of things! 🎉"

    now = datetime.now()
    task_summary = "\n".join(
        f"- {t['title']} (Priority: {t.get('priority', 'medium')}, "
        f"Deadline: {t.get('deadline', 'none')}, "
        f"Duration: {t.get('duration_min', 60)} min)"
        for t in pending
    )

    prompt = f"""Current time: {now.strftime('%A, %B %d %Y, %I:%M %p')}

User's pending tasks:
{task_summary}

Based on urgency (deadline proximity), priority level, and effort required,
recommend what the user should work on RIGHT NOW. Be specific, encouraging, 
and explain your reasoning briefly."""

    return chat_with_gemini(prompt, system_instruction="You are a productivity advisor. Be concise and actionable.")
