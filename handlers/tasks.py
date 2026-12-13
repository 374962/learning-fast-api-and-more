from fastapi import APIRouter,HTTPException
from schema.pydantic_models import Task_pydantic
from repository.task import *





router = APIRouter(prefix="/tasks")


@router.get("/",response_model = list[Task_pydantic])
async def get_all_tasks():
    return get_all_tasks_repo()



@router.get("/{id_task}",response_model = Task_pydantic)
async def get_task_by_id(id_task: int):
    return get_tasks_by_id_repo(id_task)


@router.post("/",response_model = Task_pydantic)
async def create_task(name: str,pomodoro_count: int,category_id: int):
    return insert_task(name,pomodoro_count,category_id)



@router.delete("/{id_task}",response_model = Task_pydantic)
async def delete_task_handler(id_task: int):
    return delete_task(id_task)



@router.patch("/{id_task}",response_model = Task_pydantic)
async def patch_task(id_task: int,name :str):
    return patch_tasks(id_task,name)












