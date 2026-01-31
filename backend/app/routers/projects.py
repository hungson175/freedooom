from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.project import create_project, list_projects
from app.database import get_db
from app.schemas.project import ProjectCreate, ProjectResponse

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create(data: ProjectCreate, db: AsyncSession = Depends(get_db)):
    return await create_project(db, data)


@router.get("", response_model=list[ProjectResponse])
async def list_all(db: AsyncSession = Depends(get_db)):
    return await list_projects(db)
