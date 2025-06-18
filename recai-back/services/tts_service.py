# services/tts_service.py
"""
Abstraction TTS (Text-to-Speech)
--------------------------------
• En CI / tests : stub mémoire ultra-rapide.
• En prod       : vraie synthèse Coqui-TTS.

Variables d'environnement reconnues
-----------------------------------
TTS_FAKE   = "1"  ➜  force le stub        (défaut)
            = "0"  ➜  active Coqui-TTS

TTS_MODEL  = nom complet du modèle
            ex: "tts_models/fr/mai/tacotron2-DDC"
"""

from __future__ import annotations

import os
import uuid
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Tuple, Union, Optional

# ───────────────────────────────────────────────────────────────
# 1)  Configuration
# ───────────────────────────────────────────────────────────────
_FAKE_MODE = os.getenv("TTS_FAKE", "1") != "0"          # par défaut on fake
_MODEL_NM  = os.getenv("TTS_MODEL", "tts_models/fr/mai/tacotron2-DDC")

# ───────────────────────────────────────────────────────────────
# 2)  Structures communes
# ───────────────────────────────────────────────────────────────
@dataclass
class _Job:
    status: str         = "pending"
    progress: float     = 0.0
    # optionnel : chemin résultat, texte, etc.
    meta: dict          = field(default_factory=dict)


# ───────────────────────────────────────────────────────────────
# Jobs en mémoire
# ───────────────────────────────────────────────────────────────
_JOBS: Dict[str, "_Job"] = {}
_LOCK = threading.Lock()

def job_exists(job_id: str) -> bool:
    """
    True si le job est présent dans le stub mémoire.
    En mode réel on renvoie toujours False (pas de suivi persistant).
    """
    return job_id in _JOBS

_LOCK = threading.Lock()

# ───────────────────────────────────────────────────────────────
# 3)  Stub helpers
# ───────────────────────────────────────────────────────────────
def _fake_progress(job_id: str) -> Tuple[str, float]:
    """Fait progresser de +0.5 à chaque appel, puis completed."""
    with _LOCK:
        job = _JOBS.get(job_id)
        if job is None:
            return "pending", 0.0

        job.progress = min(job.progress + 0.5, 1.0)
        job.status   = "completed" if job.progress >= 1.0 else "running"
        return job.status, job.progress


def _fake_synthesize(text: str, voice_id: str, dst: Path) -> Path:
    """Écrit un faux MP3 rempli de zéros (1 Ko)."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(b"\x00" * 1024)
    return dst


# ───────────────────────────────────────────────────────────────
# 4)  Implémentation réelle (chargée à la demande)
# ───────────────────────────────────────────────────────────────
_TTS: Optional["TTS"] = None  # cache singleton (déclaré comme str pour Mypy)

def _real_tts():
    global _TTS
    if _TTS is None:
        from TTS.api import TTS  # import paresseux
        _TTS = TTS(model_name=_MODEL_NM, gpu=False)
    return _TTS


def _real_synthesize(text: str, voice_id: str, dst: Path) -> Path:
    """Appelle Coqui-TTS puis retourne dst."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    _real_tts().tts_to_file(text=text, file_path=str(dst))
    return dst


# ───────────────────────────────────────────────────────────────
# 5)  API publique
# ───────────────────────────────────────────────────────────────
def submit_job(text: str, voice_id: str) -> str:
    """
    Lance une synthèse *asynchrone* (en stub on ne fait rien).
    Renvoie l'identifiant de job.
    """
    job_id = str(uuid.uuid4())
    with _LOCK:
        _JOBS[job_id] = _Job(meta={"text": text, "voice_id": voice_id})
    return job_id


def get_job_status(job_id: str) -> Tuple[str, float]:
    """
    • Stub : progression simulée.
    • Réel : toujours completed, progress=1.0 (on travaille en synchrone).
    """
    if _FAKE_MODE:
        return _fake_progress(job_id)

    # mode réel : job non stocké, on renvoie completed instantanément
    return ("completed", 1.0)


def synthesize(text: str, voice_id: str, dst: Union[str, Path]) -> Path:
    """
    Génère un MP3 *bloquant* à `dst`.
    Retourne le *Path* final.
    """
    dst = Path(dst)
    return (
        _fake_synthesize if _FAKE_MODE else _real_synthesize
    )(text, voice_id, dst)


def submit_avatar_clone(avatar_id: str, avatar_dir: Path) -> None:
    """
    Génère un *voice-clone.mp3* factice/réel pour l’avatar complet.
    Utilisé par `services.avatar_service`.
    """
    synthesize(
        text="Clone vocal d'avatar.",
        voice_id="default",
        dst=avatar_dir / "voice-clone.mp3",
    )

# ─────────────────────────────  fin du module  ─────────────────────────────
