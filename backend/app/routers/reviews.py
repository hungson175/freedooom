from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.review import create_review, get_project_or_none, list_reviews
from app.database import get_db
from app.schemas.review import ReviewCreate, ReviewResponse

router = APIRouter(prefix="/projects/{project_id}/reviews", tags=["reviews"])


@router.post("", response_model=ReviewResponse, status_code=status.HTTP_201_CREATED)
async def create(project_id: int, data: ReviewCreate, db: AsyncSession = Depends(get_db)):
    project = await get_project_or_none(db, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return await create_review(db, project_id, data)


@router.get("", response_model=list[ReviewResponse])
async def list_all(project_id: int, db: AsyncSession = Depends(get_db)):
    project = await get_project_or_none(db, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return await list_reviews(db, project_id)
