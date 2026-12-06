from fastapi import FastAPI
from class_model import (Model_user,
                         User,
                         Product_input,
                         Product_response,
                         Response_model_get_user_id,
                         Response_instructor_for_experience)
import random
app=FastAPI()



instructors = [
    {"id": 1, "name": "Александр", "city": "kazan", "experience": 5},
    {"id": 2, "name": "Иван", "city": "moscow", "experience": 3},
    {"id": 3, "name": "Гоша", "city": "kazan", "experience": 1},
    {"id": 4, "name": "Дмитрий", "city": "moscow", "experience": 7},
    {"id": 5, "name": "Максим", "city": "piter", "experience": 4}
]












@app.get("/hello")
def one():
    return "Привет, мир!"


@app.get("/user",response_model=Model_user)
def two():
    return {"name":"Александр","age": 25,"city": "Москва"}



@app.post("/test")
def test(user: User) -> User:
    if user.age < 18:
        user.is_adult = False
        return user

    user.is_adult = True
    return user

@app.post("/product",response_model=Product_response)
def product(pr: Product_input) ->Product_response:
    return Product_response(name=pr.name,
                            price=pr.price,
                            count=pr.count,
                            total_price=pr.price*pr.count)


@app.get("/users/{user_id}",response_model=Response_model_get_user_id)
def xz(id: int) ->Response_model_get_user_id:
    temp = random.randint(1,2)
    temp_str = ""
    if temp == 1:
        temp_str = "найдено"
    else:
        temp_str = "не найдено"

    return Response_model_get_user_id(user_id = id,message = temp_str)
    

@app.get("/instructorss")
def get_instructors_for_city(city: str) ->list:
    a = []
    for i in instructors:
        if i.get("city") == city:
            a.append(i)
    return a


@app.get("/instructors",response_model=Response_instructor_for_experience)
def get_instructors_for_city_and_experience(city: str,experience :int):
    a = []
    for i in instructors:
        if i.get("city") == city and i.get("experience") > experience:
           a.append(i)

    return Response_instructor_for_experience(l=a)



