from pydantic import BaseModel
from uuid import UUID

class InferRequest(BaseModel):
    text: str
    clone_id: UUID

class InferResponse(BaseModel):
    clone_id: UUID
    embeddings: list[float]
