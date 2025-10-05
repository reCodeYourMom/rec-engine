# database/models/look.py
from sqlalchemy import Column, String, ForeignKey, Text
from database.base import Base

class Look(Base):
    __tablename__ = "look"

    id = Column(String, primary_key=True)
    clone_id = Column(String, ForeignKey("clones.id"), nullable=False)

    # → champs ajoutés pour Sprint 2
    name = Column(String, nullable=False)
    decor_context = Column(Text, nullable=True)
    audio_path = Column(String, nullable=True)

    video_source_path = Column(String, nullable=False)
    face_path = Column(String, nullable=False)
