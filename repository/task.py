from database import Task,Category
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


def patch_tasks(id_task: int,name: str):
    ses = get_session()
    req = update(Task).where(Task.id == id_task).values(name = name).returning(Task.id)
    with ses() as session:
        res = session.execute(req)
        patched_id = res.scalar_one_or_none()
        session.commit()

    if patched_id is None:
        raise HTTPException(status_code = 404,detail = "не найдено")

    return get_tasks_by_id_repo(id_task)


def delete_task(id_task: int):
    delete_task = get_tasks_by_id_repo(id_task)
    ses = get_session()
    req = delete(Task).where(Task.id == id_task)
    with ses() as session:
        session.execute(req)
        session.commit()
    return delete_task
    
    


def insert_task(name_task: str,pomodoro_count: int,categories_id: int):
    ses = get_session()
    req = insert(Task).values(name = name_task,pomodoro_count = pomodoro_count,categories_id = categories_id).returning(Task.id)
    with ses() as session:
        res = session.execute(req)
        gg = res.scalar_one_or_none()
        if gg is None:
            raise HTTPException(status_code = 500,detail = "оишбка создания")

        session.commit()

    return get_tasks_by_id_repo(gg)

