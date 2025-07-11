from fastapi import FastAPI, Depends
import os
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.database import get_session
from app.api.avatars import router as avatars_router  # ← doit correspondre au chemin

app = FastAPI()

@app.get("/health", tags=["health"])
def health(db: Session = Depends(get_session)):
    result = {"database": "error", "avatars_dir": False}
    try:
        db.execute(text("SELECT 1"))
        result["database"] = "ok"
    except SQLAlchemyError:
        result["database"] = "error"
    avatars_dir = os.getenv("AVATAR_DATA_DIR", "/app/data/avatars")
    result["avatars_dir"] = os.path.isdir(avatars_dir)
    return result

app.include_router(avatars_router)  # ← indispensable

from app.api.clones import router as clones_router
app.include_router(clones_router)
