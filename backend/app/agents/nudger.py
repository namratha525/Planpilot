from datetime import datetime
from app.services.gemini import chat_with_gemini


def generate_nudge(tasks: list) -> str:
    if not tasks:
        return "No tasks yet! Tell me what's on your plate and I'll help you stay on track. 💪"

    pending = [t for t in tasks if t.get("status") != "completed"]
    if not pending:
        return "Everything's done! Take a well-deserved break. 🌟"

    now = datetime.now()
    task_summary = "\n".join(
        f"- {t['title']} (Priority: {t.get('priority', 'medium')}, Deadline: {t.get('deadline', 'none')})"
        for t in pending
    )

    prompt = f"""Current time: {now.strftime('%A, %B %d %Y, %I:%M %p')}

User's pending tasks:
{task_summary}

Generate a motivating, context-aware nudge. Consider:
- How close deadlines are
- Time of day (suggest breaks if late, focus if morning)
- Be specific about which task to tackle
- Keep it short (2-3 sentences max)
- Use a friendly, encouraging tone with an emoji"""

    return chat_with_gemini(prompt, system_instruction="You are a supportive productivity coach.")
