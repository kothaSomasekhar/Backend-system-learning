from app.repositories.items import add_item,list_items
from app.models.schemas import Item
async def create_item(item:Item):
    await add_item(item.name,item.price)
    return item
async def get_items():
    return await list_items()