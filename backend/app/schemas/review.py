from datetime import datetime

from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    reviewer_name: str | None = None
    content: str = Field(..., min_length=1)
    rating: int | None = Field(None, ge=1, le=5)


class ReviewResponse(BaseModel):
    id: int
    project_id: int
    reviewer_name: str | None
    content: str
    rating: int | None
    created_at: datetime

    model_config = {"from_attributes": True}
