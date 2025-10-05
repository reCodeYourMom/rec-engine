from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime
from database.base import Base

class Clone(Base):
    __tablename__ = "clones"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)