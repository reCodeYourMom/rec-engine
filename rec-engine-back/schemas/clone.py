from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CloneResponse(BaseModel):
    clone_id: str
    name: str
    description: Optional[str] = None
    created_at: datetime
    look_preview_url: str
    audio_preview_url: str

    class Config:
        orm_mode = True