from typing import Optional
from pydantic import BaseModel, Field

class DiscussionCreate(BaseModel):
    model_config = {"from_attributes": True}
    reading_list_id: int
    content: str = Field(min_length=1)

class DiscussionUpdate(BaseModel):
    model_config = {"from_attributes": True}
    content: Optional[str] = Field(None, min_length=1)

class DiscussionResponse(BaseModel):
    id: int
    content: Optional[str] = None

    class Config:
        from_attributes = True