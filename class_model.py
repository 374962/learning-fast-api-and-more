from pydantic import BaseModel

class Instructor(BaseModel):
    id: int
    name: str
    city: str
    experience: int


class Model_user(BaseModel):
    name: str
    age: int
    city: str


class User(BaseModel):
    name: str
    age : int
    is_adult: bool


class Product_input(BaseModel):
    name: str
    price: int
    count: int


class Product_response(BaseModel):
    name: str
    price: int
    count: int
    total_price: int


class Response_model_get_user_id(BaseModel):
    user_id:int
    message:str


class Response_instructor_for_experience(BaseModel):
    l:list[Instructor]

