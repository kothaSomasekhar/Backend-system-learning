from app.repositories.memory import add_item,list_items
from app.models.schemas import Item
def create_item(item:Item)->Item:
    return add_item(item.dict())
def get_items():
    return list_items()