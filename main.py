from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class Person(BaseModel):
    name: str
    age: int




@app.get("/hui",
         response_model=Person)
def hui():
    print(123)
    return Person(name = "гоша",age = 12)


@app.post("/")
def hello():
    print("hello world!!!")
    return "hello world!!!"

