import builtins
from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class ReadingList(Base):
    __tablename__ = 'reading_list'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    book_title = Column(String, nullable=False)
    book_author = Column(String, nullable=False)

    @builtins.property
    def user(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.user_id is None:
            return None
        from app.models.user import User
        return _sess.query(User).get(self.user_id)
