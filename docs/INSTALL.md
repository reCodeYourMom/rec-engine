# INSTALLATION GUIDE

Ce guide décrit les étapes pour configurer et exécuter l'application en local.

---

## 1. Prérequis

* **Python** 3.11 ou ultérieur installée
* **pip** (installé avec Python)
* **PostgreSQL** (10+) en local ou accessible via une URL
* **git** pour cloner le REC ENGINE
* Variables d'environnement à définir (ex. dans un fichier `.env` ou directement) :

  * `DATABASE_URL` : URL de connexion à la base Postgres (ex. `postgresql://user:pass@localhost:5432/rec_engine`)
  * `AVATAR_DATA_PATH` : chemin local pour stocker les avatars (ex. `/path/to/data/avatars`)
  * `CLONE_DATA_PATH`  : chemin local pour stocker les clones (ex. `/path/to/data/clones`)
  * `CORS_ORIGINS`     : liste des origines front autorisées (ex. `http://localhost:3000`)
  * (facultatif) `TTS_FAKE=1` pour mode stub, `TTS_FAKE=0` pour Coqui-TTS réel

---

## 2. Installation pas à pas

```bash
# 1) Récupérer le code
git clone https://github.com/RECodeYourMom/rec-engine.git
cd rec-engine/rec-engine-back

# 2) Créer un environnement virtuel
python3 -m venv .venv
source .venv/bin/activate

# 3) Installer les dépendances
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 3. Lancement en local

### 3.1. Avec Docker Compose

Si vous utilisez Docker Compose (fichier `docker-compose.yml` fourni) :

```bash
docker-compose up -d postgres
# attendre que Postgres soit prêt
```

Ensuite :

```bash
# Exécuter l'API
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3.2. Sans Docker

* Démarrer PostgreSQL localement
* Vérifier que `DATABASE_URL` pointe vers votre instance
* Lancer l'application :

```bash
uvicorn app.main:app --reload
```

L'API sera accessible sur `http://localhost:8000`.

---

## 4. Exécution des migrations Alembic

Avant de lancer l'application, appliquer les migrations SQL :

```bash
# Générer une nouvelle révision (si nécessaire)
alembic revision --autogenerate -m "<description>"

# Appliquer toutes les migrations
alembic upgrade head
```

> **Note** : le module Alembic se base sur `alembic/env.py` et la variable `DATABASE_URL`.

---

*Fin du guide d'installation*
