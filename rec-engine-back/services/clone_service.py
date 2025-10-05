# services/clone_service.py
import os
import uuid
import shutil
from pathlib import Path
from typing import Optional
from fastapi import UploadFile
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from config import settings
from database.models.clone import Clone

def _clone_root() -> Path:
    """Racine où l’on stocke les clones."""
    return Path(os.getenv("CLONE_DATA_PATH", settings.CLONE_DATA_PATH))

def _stub_face_png(dst: Path) -> None:
    """Génère un mini PNG 1×1 (stub)."""
    dst.write_bytes(bytes.fromhex(
        "89504e470d0a1a0a0000000d4948445200000001"
        "000000010802000000907753de0000000a494441"
        "5408d763f800000000020001e221bc330000000049"
        "454e44ae426082"
    ))

def _stub_audio_mp3(dst: Path) -> None:
    """Génère un MP3 vide de 128 octets (stub)."""
    dst.write_bytes(b"\x00" * 128)

def create_clone(
    name: str,
    description: Optional[str],
    video_file: UploadFile,
    db: Session,
) -> str:
    """
    1) Sauvegarde la vidéo source (source.mp4)
    2) Insère le clone en base
    3) Génère face.png et voice-clone.mp3 (stubs)
    """
    cid = str(uuid.uuid4())
    root = _clone_root() / cid
    root.mkdir(parents=True, exist_ok=True)

    # 1) vidéo source
    source_path = root / "source.mp4"
    source_path.write_bytes(video_file.file.read())

    # 2) enregistrement DB
    try:
        clone = Clone(id=cid, name=name, description=description)
        db.add(clone)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise

    # 3) stubs
    _stub_face_png(root / "face.png")
    _stub_audio_mp3(root / "voice-clone.mp3")

    return cid

def get_clone(clone_id: str, db: Session) -> Optional[Clone]:
    """Récupère un clone en base par son ID."""
    return db.get(Clone, clone_id)
