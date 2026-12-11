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
    con.close()
    return [dict(row) for row in res]


@router.get("/{id_task}")
async def get_tasks_by_id(id_task: int):
    con = connect_database()
    cursor = con.cursor()
    res = cursor.execute("SELECT * FROM tasks WHERE id == ?",(id_task,)).fetchone()
    if res is None:
        con.close()
        raise HTTPException(status_code = 404,detail = "не найдено")

    con.close()
    return dict(res)



@router.post("/")
async def create_task(name: str,pomodoro_count: int, categories_id: int):
    con = connect_database()
    cursor = con.cursor()
    cursor.execute("INSERT INTO tasks (name,pomodoro_count,categories_id) VALUES (?,?,?)",(name,pomodoro_count,categories_id,))
    if cursor.rowcount == 0:
        con.rollback()
        con.close()
        raise HTTPException(status_code = 400,detail = "error")

    con.commit()
    last_id = cursor.lastrowid
    con.close()
    return {"id" : last_id}



@router.patch("/{id_task}")
async def patch_task_by_name(id_task: int,name: str):
    con = connect_database()
    cursor = con.cursor()
    cursor.execute("UPDATE tasks SET name = ? WHERE id == ?",(name,id_task,))
    if cursor.rowcount == 0:
        con.rollback()
        con.close()
        raise HTTPException(status_code = 404,detail = "ошибка")

    con.commit()

    con.close()
    return await get_tasks_by_id(id_task)

    
@router.put("/{id_task}")
async def put_task(id_task: int,name: str,pomodoro_count: int,categories_id: int):
    con = connect_database()
    cursor = con.cursor()
    cursor.execute("UPDATE tasks SET name = ?,pomodoro_count = ?,categories_id = ? WHERE id == ?",(name,pomodoro_count,categories_id,id_task,))
    if cursor.rowcount == 0:
        con.rollback()
        con.close()
        raise HTTPException(status_code = 404,detail = "не найдено")
    
    con.commit()
    con.close()
    return await get_tasks_by_id(id_task)





    

@router.delete("/{id_task}")
async def delete_task(id_task: int):
    con = connect_database()
    cursor = con.cursor()
    cursor.execute("DELETE FROM tasks WHERE id == ?",(id_task,))
    if cursor.rowcount == 0:
        con.rollback()
        con.close()
        raise HTTPException(status_code = 404,detail = "ошибка")

    con.commit()
    con.close()
    
