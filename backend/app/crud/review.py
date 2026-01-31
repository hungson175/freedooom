from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import Project
from app.models.review import Review
from app.schemas.review import ReviewCreate


async def get_project_or_none(db: AsyncSession, project_id: int) -> Project | None:
    result = await db.execute(select(Project).where(Project.id == project_id))
    return result.scalar_one_or_none()


async def create_review(db: AsyncSession, project_id: int, data: ReviewCreate) -> Review:
    review = Review(project_id=project_id, **data.model_dump())
    db.add(review)
    await db.commit()
    await db.refresh(review)
    return review


async def list_reviews(db: AsyncSession, project_id: int) -> list[Review]:
    result = await db.execute(select(Review).where(Review.project_id == project_id))
    return list(result.scalars().all())
