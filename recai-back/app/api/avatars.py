import os
import uuid
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_session
from app.core.database import Base
from sqlalchemy import Column, String, DateTime, func

router = APIRouter(prefix="/avatars", tags=["avatars"])

class AvatarCreate(BaseModel):
    name: str
    params: dict

class Avatar(Base):
    __tablename__ = "avatars"
    id = Column(String(36), primary_key=True)
    file_path = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

@router.post("", response_model=dict)
def create_avatar(payload: AvatarCreate, db: Session = Depends(get_session)):
    avatar_id = str(uuid.uuid4())
    avatars_dir = os.getenv("AVATAR_DATA_DIR", "/app/data/avatars")
    avatar_dir = os.path.join(avatars_dir, avatar_id)
    os.makedirs(avatar_dir, exist_ok=True)
    db_avatar = Avatar(id=avatar_id, file_path=avatar_dir)
    db.add(db_avatar)
    db.commit()
    return {"avatar_id": avatar_id}
