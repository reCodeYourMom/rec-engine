from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CloneResponse(BaseModel):
    clone_id: str
    name: str
    description: Optional[str]
    created_at: datetime
    look_preview_url: str
    audio_preview_url: str
