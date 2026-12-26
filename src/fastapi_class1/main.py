from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi_class1.db import Base, engine
from fastapi_class1.routers import tasks_routes


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Task API - Class 3", lifespan=lifespan)
app.include_router(tasks_routes.router)