# recai-back/routers/jobs.py
from fastapi import APIRouter, HTTPException, status

from schemas.job import (
    JobSubmitRequest,
    JobSubmitResponse,
    JobStatusResponse,
)
from services.tts_service import (
    submit_job,
    get_job_status,
    job_exists,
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
    return JobSubmitResponse(job_id=submit_job(req.text, req.voice_id))


@router.post(
    "/jobs",
    status_code=status.HTTP_201_CREATED,
    response_model=JobSubmitResponse,
)
def create_job(req: JobSubmitRequest):
    """Nouvel endpoint RESTful : retourne 201."""
    return JobSubmitResponse(job_id=submit_job(req.text, req.voice_id))


# ───────────────────────────────  Lecture  ──────────────────────────────
def _status_payload(job_id: str) -> JobStatusResponse:
    status_, progress = get_job_status(job_id)
    return JobStatusResponse(status=status_, progress=progress)


@router.get("/status/{job_id}", response_model=JobStatusResponse)
def job_status(job_id: str):
    """
    Toujours 200 : même un id inconnu doit renvoyer
    pending / 0.0 (spéc d’origine).
    """
    return _status_payload(job_id)


@router.get(
    "/jobs/{job_id}",
    response_model=JobStatusResponse,
)
def job_status_strict(job_id: str):
    """
    Variante stricte : 404 si l’id n’existe pas encore.
    Compatible avec la suite de tests.
    """
    if not job_exists(job_id):
        raise HTTPException(status_code=404, detail="Job not found")
    return _status_payload(job_id)
