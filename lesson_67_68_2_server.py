from fastapi import FastAPI
from pydantic import BaseModel

#змінна для застосунку
app = FastAPI()

class ResponseModel(BaseModel):
    message: str

@app.get("/hello_endpoint")
def hello() -> ResponseModel:# so the function is expecting fromat like responsemodel object has {message : str type}
    return ResponseModel(message = "Hello everyone from server 2")