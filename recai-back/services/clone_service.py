import os, uuid
from pathlib import Path
from typing import Optional
from fastapi import UploadFile
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from typing import Optional

from config import settings
from database.models.clone import Clone

def _clone_root() -> Path:
    return Path(os.getenv("CLONE_DATA_PATH", settings.CLONE_DATA_PATH))

def _stub_face_png(dst: Path):
    dst.write_bytes(bytes.fromhex(
        "89504e470d0a1a0a0000000d4948445200000001"
        "000000010802000000907753de0000000a494441"
        "5408d763f800000000020001e221bc330000000049"
        "454e44ae426082"
    ))

def _stub_audio_mp3(dst: Path):
    dst.write_bytes(b"\x00" * 128)

def create_clone(
    name: str,
    description: Optional[str],
    video_file: UploadFile,
    db: Session,
) -> str:
    cid = str(uuid.uuid4())
    root = _clone_root() / cid
    root.mkdir(parents=True, exist_ok=True)

    # 1) Sauvegarde vidéo
    src = root / "source.mp4"
    src.write_bytes(video_file.file.read())

    # 2) En Base
    try:
        clone = Clone(id=cid, name=name, description=description)
        db.add(clone); db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise

    # 3) Stubs
    _stub_face_png(root / "face.png")
    _stub_audio_mp3(root / "voice-clone.mp3")

    return cid

def get_clone(clone_id: str, db: Session) -> Optional[Clone]:
    return db.get(Clone, clone_id)
