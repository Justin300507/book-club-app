from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.discussion import Discussion
from app.schemas.discussion import DiscussionCreate, DiscussionUpdate, DiscussionResponse

# Create the router

discussion_router = APIRouter()

@discussion_router.get("/discussions", response_model=dict)
def get_discussions(search: str = Query(None), limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    query = db.query(Discussion)
    if search:
        query = query.filter(Discussion.content.ilike(f"%{search}%"))
    discussions = query.offset(offset).limit(limit).all()
    total = query.count()
    discussions = [DiscussionResponse.model_validate(x, from_attributes=True) for x in discussions]
    return {"items": discussions, "total": total}

@discussion_router.get("/discussions/{id}", response_model=DiscussionResponse)
def get_discussion(id: int, db: Session = Depends(get_db)):
    discussion = db.query(Discussion).filter(Discussion.id == id).first()
    if not discussion:
        raise HTTPException(status_code=404, detail="Not found")
    return discussion

@discussion_router.post("/discussions", response_model=DiscussionResponse, status_code=201)
def create_discussion(discussion_in: DiscussionCreate, db: Session = Depends(get_db)):
    discussion = Discussion(**{k: v for k, v in discussion_in.dict().items() if k in Discussion.__table__.columns.keys()})
    db.add(discussion)
    db.commit()
    db.refresh(discussion)
    return discussion

@discussion_router.put("/discussions/{id}", response_model=DiscussionResponse)
def update_discussion(id: int, discussion_in: DiscussionUpdate, db: Session = Depends(get_db)):
    discussion = db.query(Discussion).filter(Discussion.id == id).first()
    if not discussion:
        raise HTTPException(status_code=404, detail="Not found")
    for key, value in discussion_in.dict(exclude_unset=True).items():
        setattr(discussion, key, value)
    db.commit()
    db.refresh(discussion)
    return discussion

@discussion_router.delete("/discussions/{id}", status_code=204)
def delete_discussion(id: int, db: Session = Depends(get_db)):
    discussion = db.query(Discussion).filter(Discussion.id == id).first()
    if not discussion:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(discussion)
    db.commit()