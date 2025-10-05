"""
REC ENGINE - Main FastAPI Application
--------------------------------------
Point d'entrée principal de l'API REC ENGINE.
Inclut tous les routers (Clone Engine, LoRA, TTS, Jobs, Avatars, Looks, Voices).
"""
from fastapi import FastAPI, Depends
import os
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

# Configuration & Database
from config import settings
from database.session import init_db, get_db

# Routers
from routers.avatars import router as avatars_router
from routers.looks import router as looks_router
from routers.clones import router as clones_router
from routers.voices import router as voices_router
from routers.jobs import router as jobs_router
from routers.lora import router as lora_router

# Initialisation de l'application
app = FastAPI(
    title="REC ENGINE API",
    version="1.0.0",
    description="API de clonage vocal et vidéo offline avec LoRA et Coqui-TTS"
)

# Initialiser la base de données
init_db()

# CORS middleware (autoriser les origines front-end)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health", tags=["health"])
def health(db: Session = Depends(get_db)):
    """
    Vérifie l'état de l'API et de ses dépendances.
    Retourne le statut de la base de données et des répertoires de données.
    """
    result = {"database": "error", "avatars_dir": False, "clones_dir": False}
    try:
        db.execute(text("SELECT 1"))
        result["database"] = "ok"
    except SQLAlchemyError:
        result["database"] = "error"

    avatars_dir = os.getenv("AVATAR_DATA_PATH", settings.AVATAR_DATA_PATH)
    clones_dir = os.getenv("CLONE_DATA_PATH", settings.CLONE_DATA_PATH)
    result["avatars_dir"] = os.path.isdir(avatars_dir)
    result["clones_dir"] = os.path.isdir(clones_dir)
    return result

# Inclusion des routers
app.include_router(avatars_router, prefix="", tags=["avatars"])
app.include_router(looks_router, prefix="", tags=["looks"])
app.include_router(clones_router, prefix="", tags=["clones"])
app.include_router(voices_router, prefix="", tags=["voices"])
app.include_router(jobs_router, prefix="")
app.include_router(lora_router)
