from fastapi import APIRouter,HTTPException
from schema.pydantic_models import Task
from repository.task import *





router = APIRouter(prefix="/tasks")


@router.get("/")
async def get_all_tasks():
    return get_all_tasks_repo()

@router.get("/{id_task}")
async def get_task_by_id(id_task: int):
    return get_tasks_by_id_repo(id_task)

