import builtins
from app.database import Base
from sqlalchemy import Column, Integer, String
class User(Base):
    __tablename__ = 'users'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    username = Column(String, nullable=False)

    hashed_password = Column(String, nullable=True)
    reading_lists = Column(String, server_default='', nullable=False)
    @builtins.property
    def reading_lists(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None:
            return []
        from app.models.readinglist import ReadingList
        return _sess.query(ReadingList).filter(ReadingList.user_id == self.id).all()
