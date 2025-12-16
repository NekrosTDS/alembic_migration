from fastapi import APIRouter, HTTPException
import logging
from schemas import TaskResponse

router = APIRouter()

# Примерная имитация БД задач
_fake_tasks = {
    10: {"id": 10, "title": "Buy milk", "description": "2 liters", "completed": False},
    20: {"id": 20, "title": "Read book", "description": None, "completed": True},
}

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    logger = logging.getLogger("tasks")

    # Валидация предела
    if task_id > 1000:
        logger.error(f"Task id {task_id} is out of allowed range")
        raise HTTPException(status_code=422, detail="task_id is too large (max 1000)")

    task = _fake_tasks.get(task_id)
    if not task:
        logger.error(f"Task with id={task_id} not found")
        raise HTTPException(status_code=404, detail="Task not found")

    return task
