from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatMessage
from app.agents.orchestrator import orchestrate
from app.services.firestore import get_user_tasks, add_task, add_subtasks

router = APIRouter()


@router.post("/chat")
async def chat(msg: ChatMessage):
    try:
        tasks = get_user_tasks(msg.user_id)
        result = await orchestrate(msg.message, msg.user_id, tasks)

        # If a plan was generated, save subtasks
        if result.get("plan"):
            for item in result["plan"]:
                add_task(msg.user_id, {
                    "title": item["task"],
                    "duration_min": item.get("duration_min", 60),
                    "priority": item.get("priority", "medium"),
                })

        # If a quick task was added
        if result.get("task_data"):
            add_task(msg.user_id, {
                "title": result["task_data"].get("title", ""),
                "deadline": result["task_data"].get("deadline"),
                "priority": result["task_data"].get("priority", "medium"),
            })

        return {"reply": result["response"], "intent": result["intent"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
