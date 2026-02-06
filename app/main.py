from fastapi import FastAPI
from app.api.routes import router
from app.core.database import connect_db,disconnect_db

app=FastAPI()

@app.on_event("startup")
async def startup():
    await connect_db()
@app.on_event("shutdown")
async def shutdown():
    await disconnect_db()

app.include_router(router)        