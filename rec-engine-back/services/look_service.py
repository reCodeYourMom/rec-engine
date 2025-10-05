import os
import uuid
import shutil
from pathlib import Path
from typing import List, Optional

from fastapi import UploadFile, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import and_

from config import settings
from services.tts_service import synthesize
from database.models.look import Look
from .avatar_service import _stub_face_png

# Root directory for avatar look assets
ROOT = Path(os.getenv("AVATAR_DATA_PATH", settings.AVATAR_DATA_PATH))


def list_looks(avatar_id: str, db: Session) -> List[Look]:
    """
    Return all user-defined looks for the given avatar,
    excluding any stub entries (name is None or empty).
    """
    return (
        db.query(Look)
        .filter(
            Look.clone_id == avatar_id,
            and_(Look.name.isnot(None), Look.name != "")
        )
        .all()
    )


def create_look(
    avatar_id: str,
    name: str,
    decor_context: str,
    file: UploadFile,
    db: Session,
) -> str:
    """
    Save uploaded video, create DB record, generate placeholder face and audio.
    """
    look_id = str(uuid.uuid4())
    look_dir = ROOT / avatar_id / "looks" / look_id
    look_dir.mkdir(parents=True, exist_ok=True)

    # 1) Save video source
    video_path = look_dir / "source.mp4"
    file.file.seek(0)
    with open(video_path, "wb") as out:
        shutil.copyfileobj(file.file, out)

    # 2) Insert DB record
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

    # 3) Generate stub face image
    _stub_face_png(Path(look.face_path))

    # 4) Generate initial audio preview
    audio_path = look_dir / "audio.mp3"
    synthesize("Bonjour, ceci est un test.", "default", audio_path)
    look.audio_path = str(audio_path)
    db.commit()

    return look_id


def delete_look(look_id: str, db: Session) -> bool:
    """
    Remove look record and delete all associated files.
    Returns True if deleted, False if not found.
    """
    look = db.get(Look, look_id)
    if not look:
        return False

    # Delete DB record
    db.delete(look)
    db.commit()

    # Remove files on disk
    look_dir = Path(look.video_source_path).parent
    shutil.rmtree(look_dir, ignore_errors=True)
    return True


def synthesize_preview(look_id: str, db: Session) -> Optional[str]:
    """
    Return path to audio preview, generating it if missing.
    """
    look = db.get(Look, look_id)
    if not look:
        return None

    audio_path = Path(
        look.audio_path or (Path(look.video_source_path).parent / "audio.mp3")
    )
    if not audio_path.exists():
        synthesize("Bonjour, ceci est un test.", "default", audio_path)
        look.audio_path = str(audio_path)
        db.commit()

    return str(audio_path)
