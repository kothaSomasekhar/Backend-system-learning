from app.core.database import fetch,execute
async def add_item(name:str,price:float):
    await execute(
        "INSERT INTO items (name,price) VALUES ($1,$2)",name,price
    )
async def list_items():
    rows=await fetch("SELECT id,name,price FROM items")
    return [dict(r) for r in rows]