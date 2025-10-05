from pydantic import BaseModel
from typing import Optional

class LookCreate(BaseModel):
    name: str
    decor_context: Optional[str] = None

class LookResponse(BaseModel):
    id: str
    clone_id: str
    name: str
    decor_context: str
    video_source_path: str
    face_path: str
    audio_path: Optional[str]

class LookCreateResponse(BaseModel):
    look_id: str