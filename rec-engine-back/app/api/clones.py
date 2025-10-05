import os
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import Optional
import shutil

from config import settings
from schemas.clone import CloneResponse
from services.clone_service import create_clone, get_clone
from database.session import get_db

router = APIRouter()


def _clone_root() -> Path:
    return Path(os.getenv("CLONE_DATA_PATH", settings.CLONE_DATA_PATH))


@router.post("/clone", response_model=dict)
def post_clone(
    name: str = Form(...),
    description: Optional[str] = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    # 1) create DB entry (stubbed) and get clone ID
    cid = create_clone(name, description, file, db)
    # 2) prepare clone directory
    root = _clone_root() / cid
    root.mkdir(parents=True, exist_ok=True)
    # 3) save uploaded source video as source.mp4
    file.file.seek(0)
    source_path = root / "source.mp4"
    with open(source_path, "wb") as out:
        shutil.copyfileobj(file.file, out)
    # 4) stub placeholder assets
    # empty PNG placeholder for look preview
    look_placeholder = root / "face.png"
    if not look_placeholder.exists():
        look_placeholder.write_bytes(b"")
    # empty MP3 placeholder for audio preview
    audio_placeholder = root / "voice-clone.mp3"
    if not audio_placeholder.exists():
        audio_placeholder.write_bytes(b"")
    return {"clone_id": cid}


@router.get("/clone/{clone_id}", response_model=CloneResponse)
def get_clone_info(clone_id: str, db: Session = Depends(get_db)):
    c = get_clone(clone_id, db)
    if not c:
        raise HTTPException(404, "Clone not found")
    return CloneResponse(
        clone_id=c.id,
        name=c.name,
        description=c.description,
        created_at=c.created_at,
        look_preview_url=f"/clone/{c.id}/preview/look",
        audio_preview_url=f"/clone/{c.id}/preview/audio",
    )


@router.get("/clone/{clone_id}/preview/look")
def preview_look(clone_id: str):
    p = _clone_root() / clone_id / "face.png"
    if not p.exists():
        raise HTTPException(404, "Look preview not found")
    return FileResponse(p, media_type="image/png")


@router.get("/clone/{clone_id}/preview/audio")
def preview_audio(clone_id: str):
    p = _clone_root() / clone_id / "voice-clone.mp3"
    if not p.exists():
        raise HTTPException(404, "Audio preview not found")
    return FileResponse(p, media_type="audio/mpeg")
