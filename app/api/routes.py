from fastapi import APIRouter
from app.services.logic import create_item,get_items
from app.models.schemas import Item
router=APIRouter()
@router.post("/items")
async def add(item:Item):
    return create_item(item)
@router.get("/items")
async def list_all():
    return get_items()