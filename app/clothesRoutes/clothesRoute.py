from fastapi import FastAPI, APIRouter, Body, Request, Response, HTTPException, status
from dotenv import dotenv_values
from ..models import *
from ..config import db

clothesRouter = APIRouter()

@clothesRouter.get("/{cloth}/get")
async def get_all(cloth: str):
    try:
        data = list(db[cloth].find())
        return all_items(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching {cloth}: {e}")

@clothesRouter.post("/{cloth}/create")
async def create_item(cloth: str,new_item: ItemClass):
    try:
        resp = db[cloth].insert_one(dict(new_item))
        return {"status_code": 200, "id": str(resp.inserted_id)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error occurred: {e}")


@clothesRouter.get("/{cloth}/geto/{id}")
async def get_item_id(cloth: str,id: str):
    try:
        data = list(db[cloth].find())
        resp = return_value2(data,id)
        return resp
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error occurred: {e}")