# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/hello")
# async def hello():
#     return {"msg": "Hola desde FastAPI en Azure Functions"}

# @app.get("/items/{item_id}")
# async def read_item(item_id: int):
#     return {"item_id": item_id}

from app.main import app




