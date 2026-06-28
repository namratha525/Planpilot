from google.cloud import firestore
import os
from datetime import datetime

db = firestore.Client(project=os.getenv("GOOGLE_CLOUD_PROJECT"))


def get_user_tasks(user_id: str) -> list:
    docs = db.collection("users").document(user_id).collection("tasks").stream()
    return [{"id": doc.id, **doc.to_dict()} for doc in docs]


def add_task(user_id: str, task_data: dict) -> dict:
    task_data["status"] = task_data.get("status", "pending")
    task_data["created_at"] = datetime.now().isoformat()
    ref = db.collection("users").document(user_id).collection("tasks").add(task_data)
    return {"id": ref[1].id, **task_data}


def update_task(user_id: str, task_id: str, updates: dict) -> dict:
    updates["updated_at"] = datetime.now().isoformat()
    db.collection("users").document(user_id).collection("tasks").document(task_id).update(updates)
    return {"id": task_id, **updates}


def delete_task(user_id: str, task_id: str):
    db.collection("users").document(user_id).collection("tasks").document(task_id).delete()


def add_subtasks(user_id: str, parent_task_id: str, subtasks: list) -> list:
    batch = db.batch()
    task_ref = db.collection("users").document(user_id).collection("tasks").document(parent_task_id)
    created = []
    for st in subtasks:
        st["status"] = "pending"
        st["parent_id"] = parent_task_id
        st["created_at"] = datetime.now().isoformat()
        ref = db.collection("users").document(user_id).collection("tasks").document()
        batch.set(ref, st)
        created.append({"id": ref.id, **st})
    batch.commit()
    return created
