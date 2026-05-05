from fastapi import FastAPI
from pydantic import BaseModel

#змінна для застосунку
app = FastAPI()

class ResponseModel(BaseModel):
    message: str
#запуск
#uvicorn [file]:[zminna] --host [ip address] --port

#функція на сервері

#[var for application].[http method].([path])
#def func ...

# @app.get("/hello_endpoint")
# def hello():
#     return {"Hello everyone":"hello world"}
#
#
# @app.get("/register/{user_name}")
# def register_user(user_name: str):
#     return {
#         "user_name": user_name,
#         "is_authenticated": True,
#     }
#

@app.get("/hello_endpoint")
def hello() -> ResponseModel:# so the function is expecting fromat like responsemodel object has {message : str type}
    return ResponseModel(message = "Hello everyone")

# # uvicorn lesson_67_68:app --host 127.0.0.1 --port 8000
# @app.get("/hello_endpoint")
# def hello() -> ResponseModel:# so the function is expecting fromat like responsemodel object has {message : str type}
#     return ResponseModel(message = "Hello everyone from server 2")
# uvicorn lesson_67_68:app --host 127.0.0.1 --port 8001

