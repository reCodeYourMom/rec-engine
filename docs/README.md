# REC ENGINE – README

## Vue d’ensemble

REC ENGINE est une plateforme 100 % offline de clonage vocal et vidéo utilisant des modèles open source. Elle permet de créer des avatars numériques (visuel + voix), d’associer des looks, de générer des scripts en audio, puis de produire une vidéo animée synchronisée labialement. Le projet vise à offrir une solution modulable et protégée par brevet pour des applications internes et industrielles nécessitant confidentialité et performance.

## Contexte & objectifs

* **Valeur ajoutée** : Permettre aux entreprises de produire des contenus vidéo personnalisés à grande échelle sans dépendance cloud, tout en maîtrisant la chaîne technologique.
* **Objectifs du MVP** :

  1. **Clone Engine** : upload vidéo HD → extraction look + stub voix
  2. **LoRA Engine** : fine-tuning et inférence sur texte s’appuyant sur le clone
  3. **TTS Engine** : synthèse audio réaliste à partir des embeddings
  4. **Orchestration** : pipeline end-to-end conteneurisé et testable
* **Protection** : documentation IP/IT prête pour dépôt de brevet.

## Architecture générale

```
┌──────────────────────┐           ┌───────────────┐
│  Clone Engine       │           │  PostgreSQL   │
│  • POST /clone      │<──────────┤  Database     │
│  • GET /clone/{id}  │           └───────────────┘
├──────────────────────┤
│  LoRA Engine        │
│  • POST /lora/infer │
├──────────────────────┤
│  TTS Engine         │
│  • POST /tts/synthesize   │
└──────────────────────┘
         │       │
         └───┬───┘
             ▼
    ┌──────────────────┐
    │  Orchestration   │
    │  (docker-compose)│
    └──────────────────┘
```

* Les services communiquent via HTTP REST sur un réseau Docker interne.
* Les données persistantes (vidéos, modèles, audios) sont stockées dans des volumes Docker.

## Stack technique

* **Backend** : FastAPI, Uvicorn
* **ORM & BDD** : SQLAlchemy, Alembic, PostgreSQL
* **Machine Learning** : HuggingFace LoRA, Coqui-TTS
* **Orchestration & Packaging** : Docker, Docker Compose
* **Tests & Qualité** : Pytest, flake8, GitHub Actions CI
* **Documentation IP** : Markdown, diagrammes Mermaid/UML
