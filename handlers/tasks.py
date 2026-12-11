from fastapi import APIRouter,HTTPException
from schema.pydantic_models import Task
from test_data import tasks
import random
from database import connect_database


router = APIRouter(prefix="/tasks")


@router.get("/")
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
async def create_task(id_task: int,name: str,pomodoro_count: int, categories_id: int):
    con = connect_database()
    cursor = con.cursor()
    cursor.execute("INSERT INTO tasks (id,name,pomodoro_count,categories_id) VALUES (?,?,?,?);",
                   (id_task,name,pomodoro_count,categories_id))
    con.commit()
    con.close()
    return



@router.patch("/{id_task}")
async def patch_task_by_name(id_task: int,name: str,pomodoro_count: int,categories_id: int):
    con = connect_database()
    cursor = con.cursor()
    cursor.execute("UPDATE tasks SET name = ? WHERE id == ?",(name,id_task))
    con.commit()
    con.close()
    return


@router.delete("/{id_task}",response_model = Task)
async def delete_task(id_task: int):
    for task in tasks:
        if task["id"] == id_task:
            tasks.remove(task)
            return task
    raise HTTPException(status_code = 404,detail = "не найдено")


