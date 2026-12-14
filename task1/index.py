
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.post("/add")
def add(num1:int,num2:int):
    return {
            "result":num1+num2
    }
@app.post("/sub")
def sub(num1:int,num2:int):
    return {
            "result":num1-num2
    }
@app.post("/mult")
def mult(num1:int,num2:int):
    return {
            "result":num1*num2
    }
@app.post("/div")
def div(num1:int,num2:int):
    return {
            "result":num1/num2
    }


