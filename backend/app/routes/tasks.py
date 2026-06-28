from fastapi import APIRouter, HTTPException
from app.models.schemas import TaskCreate, TaskUpdate
from app.services.firestore import get_user_tasks, add_task, update_task, delete_task

router = APIRouter()


@router.get("/tasks/{user_id}")
async def list_tasks(user_id: str):
    return get_user_tasks(user_id)


@router.post("/tasks/{user_id}")
async def create_task(user_id: str, task: TaskCreate):
    data = task.model_dump(exclude_none=True)
    if data.get("deadline"):
        data["deadline"] = data["deadline"].isoformat()
    return add_task(user_id, data)


@router.put("/tasks/{user_id}/{task_id}")
async def edit_task(user_id: str, task_id: str, task: TaskUpdate):
    updates = task.model_dump(exclude_none=True)
    return update_task(user_id, task_id, updates)


@router.delete("/tasks/{user_id}/{task_id}")
async def remove_task(user_id: str, task_id: str):
    delete_task(user_id, task_id)
    return {"status": "deleted"}
