from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.readinglist import ReadingList
from app.schemas.reading_list import ReadingListCreate, ReadingListUpdate
from app.utils.auth import get_current_user

reading_list_router = APIRouter()

@reading_list_router.get('/reading_lists')
def get_reading_lists(search: str = '', limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    query = db.query(ReadingList).filter(ReadingList.book_title.ilike(f'%{search}%'))
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {'items': items, 'total': total}

@reading_list_router.get('/reading_lists/{id}')
def get_reading_list(id: int, db: Session = Depends(get_db)):
    reading_list = db.query(ReadingList).filter(ReadingList.id == id).first()
    if not reading_list:
        raise HTTPException(status_code=404, detail='Not found')
    return reading_list

@reading_list_router.post('/reading_lists', status_code=201)
def create_reading_list(reading_list_in: ReadingListCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    reading_list = ReadingList(**{k: v for k, v in reading_list_in.dict().items() if k in ReadingList.__table__.columns.keys()})
    reading_list.user_id = current_user.id
    db.add(reading_list)
    db.commit()
    db.refresh(reading_list)
    return reading_list

@reading_list_router.put('/reading_lists/{id}')
def update_reading_list(id: int, reading_list_in: ReadingListUpdate, db: Session = Depends(get_db)):
    reading_list = db.query(ReadingList).filter(ReadingList.id == id).first()
    if not reading_list:
        raise HTTPException(status_code=404, detail='Not found')
    for key, value in reading_list_in.dict(exclude_unset=True).items():
        setattr(reading_list, key, value)
    db.commit()
    db.refresh(reading_list)
    return reading_list

@reading_list_router.delete('/reading_lists/{id}', status_code=204)
def delete_reading_list(id: int, db: Session = Depends(get_db)):
    reading_list = db.query(ReadingList).filter(ReadingList.id == id).first()
    if not reading_list:
        raise HTTPException(status_code=404, detail='Not found')
    db.delete(reading_list)
    db.commit()