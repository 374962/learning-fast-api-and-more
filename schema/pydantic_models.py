from pydantic import BaseModel,ConfigDict

class Task_pydantic(BaseModel):
    model_config = ConfigDict(from_attributes=True)


    id: int
    name: str
    pomodoro_count: int
    categories_id :int