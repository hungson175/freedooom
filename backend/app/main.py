from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.models.project import Project  # noqa: F401
from app.models.review import Review  # noqa: F401
from app.routers.projects import router as projects_router
from app.routers.reviews import router as reviews_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="freedooom", version="0.1.0", lifespan=lifespan)
app.include_router(projects_router)
app.include_router(reviews_router)


@app.get("/")
async def health_check():
    return {"app": "freedooom", "version": "0.1.0", "status": "healthy"}
