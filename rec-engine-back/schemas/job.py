# recai-back/schemas/job.py
from pydantic import BaseModel, Field
from typing import Literal


class JobSubmitRequest(BaseModel):
    text: str = Field(..., min_length=1)
    voice_id: str = "default"


class JobSubmitResponse(BaseModel):
    job_id: str


class JobStatusResponse(BaseModel):
    status: Literal["pending", "running", "completed"]
    progress: float = Field(..., ge=0.0, le=1.0)
