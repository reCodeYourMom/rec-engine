import os
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import Optional

from config import settings
from schemas.clone import CloneResponse
from services.clone_service import create_clone, get_clone
from database.session import get_db

router = APIRouter()


def _clone_root() -> Path:
    """Racine du stockage des clones."""
    return Path(os.getenv("CLONE_DATA_PATH", settings.CLONE_DATA_PATH))


@router.post("/clone", response_model=dict)
async def post_clone(
    name: str = Form(...),
    description: Optional[str] = Form(None),
    video_file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> dict:
    """Crée un nouveau clone, stocke le fichier source et les stubs."""
    cid = create_clone(name, description, video_file, db)
    return {"clone_id": cid}


@router.get("/clone/{clone_id}", response_model=CloneResponse)
def get_clone_info(clone_id: str, db: Session = Depends(get_db)) -> CloneResponse:
    """Récupère les métadonnées et les URLs de preview d'un clone."""
    clone = get_clone(clone_id, db)
    if not clone:
        raise HTTPException(status_code=404, detail="Clone not found")
    return CloneResponse(
        clone_id=clone.id,
        name=clone.name,
        description=clone.description,
        created_at=clone.created_at,
        look_preview_url=f"/clone/{clone.id}/preview/look",
        audio_preview_url=f"/clone/{clone.id}/preview/audio",
    )


@router.get("/clone/{clone_id}/preview/look")
def preview_look(clone_id: str) -> FileResponse:
    """Retourne le PNG stub du look."""
    path = _clone_root() / clone_id / "face.png"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Look preview not found")
    return FileResponse(path, media_type="image/png")


@router.get("/clone/{clone_id}/preview/audio")
def preview_audio(clone_id: str) -> FileResponse:
    """Retourne le MP3 stub de la voix clonée."""
    path = _clone_root() / clone_id / "voice-clone.mp3"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Audio preview not found")
    return FileResponse(path, media_type="audio/mpeg")
