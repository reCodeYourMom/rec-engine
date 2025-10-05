from fastapi import APIRouter, HTTPException, status
from fastapi.responses import FileResponse
from pathlib import Path
import tempfile

from schemas.job import (
    JobSubmitRequest,
    JobSubmitResponse,
    JobStatusResponse,
)
from services.tts_service import (
    submit_job,
    get_job_status,
    job_exists,
    synthesize,
    _JOBS,
)

router = APIRouter(tags=["jobs"])


# ──────────────────────────────  Création  ──────────────────────────────
@router.post(
    "/generate",
    status_code=status.HTTP_200_OK,
    response_model=JobSubmitResponse,
)
def create_job_generate(req: JobSubmitRequest):
    """Alias historique : retourne 200."""
    job_id = submit_job(req.text, req.voice_id)
    return JobSubmitResponse(job_id=job_id)


@router.post(
    "/jobs",
    status_code=status.HTTP_201_CREATED,
    response_model=JobSubmitResponse,
)
def create_job(req: JobSubmitRequest):
    """Nouvel endpoint RESTful : retourne 201."""
    job_id = submit_job(req.text, req.voice_id)
    return JobSubmitResponse(job_id=job_id)


# ───────────────────────────────  Lecture  ──────────────────────────────
def _status_payload(job_id: str) -> JobStatusResponse:
    status_, progress = get_job_status(job_id)
    return JobStatusResponse(status=status_, progress=progress)


@router.get("/status/{job_id}", response_model=JobStatusResponse)
def job_status(job_id: str):
    """
    Toujours 200 : même un id inconnu renvoie pending / 0.0.
    """
    return _status_payload(job_id)


@router.get(
    "/jobs/{job_id}",
    response_model=JobStatusResponse,
)
def job_status_strict(job_id: str):
    """
    Variante stricte : 404 si l’id n’existe pas encore.
    """
    if not job_exists(job_id):
        raise HTTPException(status_code=404, detail="Job not found")
    return _status_payload(job_id)


# ─────────────────────────────  Résultat  ──────────────────────────────
@router.get("/jobs/{job_id}/result")
def job_result(job_id: str):
    """
    Une fois le job terminé, renvoie le MP3 synthétisé.
    - 404 si l’ID est inconnu
    - 202 si le job n’est pas encore 'completed'
    """
    if not job_exists(job_id):
        raise HTTPException(status_code=404, detail="Job not found")

    status_, _ = get_job_status(job_id)
    if status_ != "completed":
        # on renvoie un 202 Accepted tant que le MP3 n’est pas prêt
        raise HTTPException(status_code=status.HTTP_202_ACCEPTED, detail="Job not completed")

    # Récupère le texte et la voix utilisés pour ce job
    meta = _JOBS[job_id].meta
    text = meta.get("text", "")
    voice_id = meta.get("voice_id", "")

    # Génère/récupère le MP3 dans un fichier temporaire
    tmp_dir = Path(tempfile.gettempdir()) / "tts_jobs"
    tmp_dir.mkdir(exist_ok=True, parents=True)
    dst = tmp_dir / f"{job_id}.mp3"
    synthesize(text, voice_id, dst)

    return FileResponse(dst, media_type="audio/mpeg")
