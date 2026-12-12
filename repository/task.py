from database.models import Task,Category
from database.database import get_session
from sqlalchemy import select,insert,update,delete
from fastapi import HTTPException




def get_all_tasks_repo():
    ses = get_session()
    req = select(Task)
    with ses() as session:
        res = session.execute(req).scalars().all()

    return res



def get_tasks_by_id_repo(id_task: int):
    ses = get_session()
    req = select(Task).where(Task.id == id_task)
    with ses() as session:
        res = session.execute(req).scalar_one_or_none()

    if res is None:
        raise HTTPException(status_code = 404,detail = "не найдено")
    
    return res


def update_tasks(id_task: int,name: str):
    ses = get_session()
    req = update(Task).where(Task.id == id_task).values(name = name)
    with ses() as session:
        res = session.execute(req)
        session.commit()


def delete_tasks(id_task: int):
    ses = get_session()
    req = delete(Task).where(Task.id == id_task)
    with ses() as session:
        session.execute(req)
        session.commit()


def insert_task(name_task: str,pomodoro_count: int,categories_id: int):
    ses = get_session()
    req = insert(Task).values(name = name_task,pomodoro_count = pomodoro_count,categories_id = categories_id)
    with ses() as session:
        session.execute(req)
        session.commit()


