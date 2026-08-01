from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.readinglist import ReadingList
from app.models.discussion import Discussion

seed_router = APIRouter()

@seed_router.post('/seed')
def seed_database(db: Session = Depends(get_db)):
    # Seed Users
    users = [
        User(username='Alex Chen'),
        User(username='Maria Garcia'),
        User(username='James Kim'),
        User(username='Emily Davis'),
        User(username='John Smith')
    ]
    for user in users:
        try:
            db.add(user)
            db.commit()
            db.refresh(user)
        except IntegrityError:
            db.rollback()  # Skip if user already exists

    # Seed Reading Lists
    reading_lists = [
        ReadingList(user_id=1, book_title='The Great Gatsby', book_author='F. Scott Fitzgerald'),
        ReadingList(user_id=1, book_title='1984', book_author='George Orwell'),
        ReadingList(user_id=2, book_title='To Kill a Mockingbird', book_author='Harper Lee'),
        ReadingList(user_id=3, book_title='Pride and Prejudice', book_author='Jane Austen'),
        ReadingList(user_id=4, book_title='Moby Dick', book_author='Herman Melville')
    ]
    for reading_list in reading_lists:
        try:
            db.add(reading_list)
            db.commit()
            db.refresh(reading_list)
        except IntegrityError:
            db.rollback()  # Skip if reading list already exists

    # Seed Discussions
    discussions = [
        Discussion(reading_list_id=1, content='What did you think of the ending?'),
        Discussion(reading_list_id=1, content='I loved the symbolism!'),
        Discussion(reading_list_id=2, content="Orwell's vision is chilling."),
        Discussion(reading_list_id=3, content='A timeless classic.'),
        Discussion(reading_list_id=4, content='A beautiful story.')
    ]
    for discussion in discussions:
        try:
            db.add(discussion)
            db.commit()
            db.refresh(discussion)
        except IntegrityError:
            db.rollback()  # Skip if discussion already exists

    return {'message': 'Database seeded successfully.'}