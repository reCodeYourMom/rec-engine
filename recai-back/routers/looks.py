# routers/looks.py
from fastapi import APIRouter, Depends, File, Form, UploadFile, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import Optional

from database.session import get_db
from services.look_service import (
    list_looks,
    create_look,
    delete_look,
    synthesize_preview,
)

router = APIRouter()

# ---------- LISTE ----------------------------------------------------------
@router.get("/avatars/{avatar_id}/looks")
def get_looks(avatar_id: str, db: Session = Depends(get_db)):
    return [l.__dict__ for l in list_looks(avatar_id, db)]   # simple dict → JSON


# ---------- CRÉATION -------------------------------------------------------
@router.post("/avatars/{avatar_id}/looks")
def post_look(
    avatar_id: str,
    name: str = Form(...),                         # ←  Form !
    decor_context: Optional[str] = Form(""),       # ←  Form !
    file: UploadFile = File(...),                  # ←  File !
    db: Session = Depends(get_db),
):
    look_id = create_look(avatar_id, name, decor_context, file, db)
    return {"look_id": look_id}


# ---------- SUPPRESSION ----------------------------------------------------
@router.delete("/looks/{look_id}")
def delete_look_route(look_id: str, db: Session = Depends(get_db)):
    if not delete_look(look_id, db):
        raise HTTPException(status_code=404, detail="Look not found")
    return {"ok": True}


# ---------- PREVIEW AUDIO --------------------------------------------------
@router.get("/looks/{look_id}/preview/audio")
def preview_audio(look_id: str, db: Session = Depends(get_db)):
    audio = synthesize_preview(look_id, db)
    if not audio:
        raise HTTPException(status_code=404, detail="Look not found")
    return FileResponse(audio, media_type="audio/mpeg")
