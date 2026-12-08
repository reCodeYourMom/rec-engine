![CI](https://github.com/reCodeYourMom/rec-engine/actions/workflows/ci.yml/badge.svg)

# REC.AI – Offline voice and video cloning platform

REC.AI is a modular voice and video generation platform that you can deploy **100% locally**, with no cloud dependency.

## Project structure

- `recai-front/`: Next.js application (UI)
- `recai-back/`: FastAPI API (TTS, processing)
- `infra/`: Docker, local orchestration
- `docs/`: Architecture, prompts, specs

## Quick launch

```bash
cd infra
docker-compose up --build
```

### Quick start

```bash
git clone … && cd recai-back
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload        # API at http://127.0.0.1:8000
```
