from app.core.db_orm import AsyncSessionLocal
from app.models.item_orm import Item
from sqlalchemy import select


async def add_item(name:str,price:float):
    async with AsyncSessionLocal() as session:
        item=Item(name=name,price=price)
        session.add(item)
        await session.commit()
        return item
    
async def list_items():
    async with AsyncSessionLocal() as session:
            result=await session.execute(
                select(Item)
            )
            return result.scalars().all()