![CI](https://github.com/<TON_ORG>/<TON_REPO>/actions/workflows/ci.yml/badge.svg)

# REC.AI – Plateforme de clonage vocal et vidéo offline

REC.AI est une plateforme modulaire de génération vocale et vidéo, déployable **100 % en local**, sans dépendance cloud.

## Structure du projet

- `recai-front/` : Application Next.js (UI)
- `recai-back/` : API FastAPI (TTS, traitement)
- `infra/` : Docker, orchestration locale
- `docs/` : Architecture, prompts, specs

## Lancement rapide

```bash
cd infra
docker-compose up --build
