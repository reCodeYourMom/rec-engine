![CI](https://github.com/<TON_ORG>/<TON_REPO>/actions/workflows/ci.yml/badge.svg)

# REC ENGINE – Plateforme de clonage vocal et vidéo offline

REC ENGINE est une plateforme modulaire de génération vocale et vidéo, déployable **100 % en local**, sans dépendance cloud. Le projet utilise des modèles IA open source (LoRA, Coqui-TTS) pour créer des avatars numériques personnalisés avec clonage de voix et synchronisation labiale.

## Structure du projet

- `rec-engine-front/` : Application Next.js (UI)
- `rec-engine-back/` : API FastAPI (Clone Engine, LoRA, TTS)
- `infra/` : Docker, orchestration locale
- `docs/` : Architecture, API, installation, spécifications IP

## Lancement rapide

```bash
cd infra
docker-compose up --build
```

### Démarrage en développement

```bash
cd rec-engine-back
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload    # API sur http://127.0.0.1:8000
```
