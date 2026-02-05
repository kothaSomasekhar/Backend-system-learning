from fastapi import APIRouter
from app.services.logic import process_name
router=APIRouter()

@router.get("/hello/{name}")
async def hello(name:str):
    result=process_name(name)
    return {"msg":result}
