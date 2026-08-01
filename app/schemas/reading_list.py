from typing import Optional
from pydantic import BaseModel, Field

class ReadingListCreate(BaseModel):
    model_config = {"from_attributes": True}
    book_title: str = Field(min_length=1)
    book_author: str = Field(min_length=1)

class ReadingListUpdate(BaseModel):
    model_config = {"from_attributes": True}
    book_title: Optional[str] = Field(None, min_length=1)
    book_author: Optional[str] = Field(None, min_length=1)

class ReadingListResponse(BaseModel):
    id: int
    book_title: Optional[str] = None
    book_author: Optional[str] = None

    class Config:
        from_attributes = True