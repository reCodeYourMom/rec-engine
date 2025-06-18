# services/look_service.py
from __future__ import annotations

import os
import uuid
from pathlib import Path
from typing import List, Optional
import shutil                           # FIX – manquait pour rmtree

from sqlalchemy.orm import Session
from sqlalchemy import and_ 
from fastapi import UploadFile, HTTPException

from config import settings
from services.tts_service import synthesize
from database.models.look import Look
from .avatar_service import _stub_face_png

ROOT = Path(settings.AVATAR_DATA_PATH)


# --------------------------------------------------------------------------- #
# CRUD
# --------------------------------------------------------------------------- #
def list_looks(avatar_id: str, db: Session) -> list[Look]:
    """
    Ne retourner que les looks « utilisateur ».
    On exclut :
      • le stub créé lors de l’upload d’avatar (name == ""  **ou** NULL)
    """
    return (
        db.query(Look)
        .filter(
            Look.clone_id == avatar_id,
            and_(Look.name.isnot(None), Look.name != "")
        )
        .all()
    )



def create_look(                     # ← signature OK
    avatar_id: str,
    name: str,
    decor_context: str,
    file: UploadFile,                # FIX : paramètre attendu par FastAPI
    db: Session,
) -> str:
    look_id = str(uuid.uuid4())
    look_dir = ROOT / avatar_id / "looks" / look_id
    look_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------ video
    video_path = look_dir / "source.mp4"
    video_path.write_bytes(file.file.read())     # FIX : utiliser *file*, pas UploadFile

    # ------------------------------------------------------------------ DB row
    look = Look(
        id=look_id,
        clone_id=avatar_id,
        name=name,
        decor_context=decor_context,
        video_source_path=str(video_path),
        face_path=str(look_dir / "face.png"),
        audio_path=None,
    )
    db.add(look)
    db.commit()

    # ------------------------------------------------------------------ stub PNG
    _stub_face_png(Path(look.face_path))

    # ---------- audio.mp3 immédiat (les tests l'attendent)
    audio_path = look_dir / "audio.mp3"
    synthesize("Bonjour, ceci est un test.", "default", audio_path)
    look.audio_path = str(audio_path)
    db.commit()

    return look_id


def delete_look(look_id: str, db: Session) -> Optional[Look]:
    look = db.get(Look, look_id)
    if look:
        db.delete(look)
        db.commit()
        # supprime tous les fichiers associés
        shutil.rmtree(Path(look.video_source_path).parent, ignore_errors=True)  # FIX : import shutil
    return look


# --------------------------------------------------------------------------- #
# Preview TTS
# --------------------------------------------------------------------------- #
def synthesize_preview(look_id: str, db: Session) -> Optional[str]:
    """
    Génère (ou renvoie) un MP3 de test pour ce look.
    """
    look = db.get(Look, look_id)
    if not look:
        return None

    audio_path = Path(
        look.audio_path
        or (Path(look.video_source_path).parent / "audio.mp3")
    )

    if not audio_path.exists():
        synthesize("Bonjour, ceci est un test.", "default", audio_path)
        look.audio_path = str(audio_path)
        db.commit()

    return str(audio_path)