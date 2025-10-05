from fastapi import APIRouter, HTTPException
from schemas.lora import InferRequest, InferResponse
from services.lora_service import infer_lora

router = APIRouter(prefix="/lora", tags=["lora"])

@router.post("/infer", response_model=InferResponse)
async def lora_infer(req: InferRequest):
    try:
        embeddings = infer_lora(text=req.text, clone_id=str(req.clone_id))
        return InferResponse(clone_id=req.clone_id, embeddings=embeddings)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {e}")
