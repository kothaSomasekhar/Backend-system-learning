import asyncpg
from app.core.config import DB_URL


_pool=None
async def connect_db():
    global _pool
    _pool=await asyncpg.create_pool(DB_URL)

async def disconnect_db():
    await _pool.close()
async def fetch(query:str,*args):
    async with _pool.acquire() as conn:
        return await conn.fetch(query,*args)
async def execute(query:str,*args):
    async with _pool.acquire() as conn:
        return await conn.execute(query,*args)
                