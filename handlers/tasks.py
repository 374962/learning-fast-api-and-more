from fastapi import APIRouter,HTTPException
from schema.pydantic_models import Task
from test_data import tasks
import random
from database import connect_database


router = APIRouter(prefix="/tasks")


@router.get("/",response_model = list[Task])
async def get_all_tasks():
    con = connect_database()
    cursor = con.cursor()
    res = cursor.execute("SELECT * FROM tasks;").fetchall()
    print(type(res))
    con.close()
    return res


@router.get("/{id_task}")
async def get_tasks_by_id(id_task: int):
    con = connect_database()
    cursor = con.cursor()
    res: Task = cursor.execute("SELECT * FROM tasks WHERE id == ?",(id_task,)).fetchone()
    print(type(res))
    return res


@router.post("/",response_model = Task)
async def create_task(name: str,pomodoro_count: int):
    index = 0
    if len(tasks) <= 0:
        index = 1
    else:
        index = tasks[-1]["id"] + 1

    task = Task(id = index,
            name = name,
            pomodoro_count = pomodoro_count,
            category_id = random.randint(1,9) #фикс
            )
    tasks.append(task)
    return task


@router.patch("/{id_task}")
async def patch_task_by_name(id_task: int,name: str):
    for task in tasks:
        if task["id"] == id_task:
            task["name"] = name
            return 
    raise HTTPException(status_code = 404,detail = "не найдено")


@router.delete("/{id_task}",response_model = Task)
async def delete_task(id_task: int):
    for task in tasks:
        if task["id"] == id_task:
            tasks.remove(task)
            return task
    raise HTTPException(status_code = 404,detail = "не найдено")


