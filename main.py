from fastapi import FastAPI, HTTPException, status
from schemas import STaskAdd, STask

app = FastAPI()

tasks = []


@app.post("/tasks", response_model=STask)
async def create_task(task: STaskAdd):
    task_dict = task.model_dump()
    task_id = len(tasks) + 1
    task_dict["id"] = task_id
    tasks.append(task_dict)
    return task_dict

@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail = f"Задача с ID {task_id} не найдена"
    )