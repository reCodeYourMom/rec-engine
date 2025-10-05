# recai-back/app/core/database.py

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import settings

# Récupère l'URL depuis la variable d'environnement
DATABASE_URL = settings.DATABASE_URL

# Crée l'engine SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base de données déclarative
Base = declarative_base()

# Dépendance FastAPI pour récupérer une session
def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
