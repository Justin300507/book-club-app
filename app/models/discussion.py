import builtins
from sqlalchemy import Column, Integer, Text, ForeignKey
from app.database import Base

class Discussion(Base):
    __tablename__ = 'discussions'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True, nullable=False)
    reading_list_id = Column(Integer, ForeignKey('reading_list.id'), nullable=False)
    content = Column(Text, nullable=False)

    @builtins.property
    def reading_list(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.reading_list_id is None:
            return None
        from app.models.readinglist import ReadingList
        return _sess.query(ReadingList).get(self.reading_list_id)
