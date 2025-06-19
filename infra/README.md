# infra

Orchestration Docker multi-service pour REC.AI

## Prérequis

- Docker & Docker-Compose installés
- Projets `recai-front` et `recai-back` clonés en parallèle

## Lancement

```bash
cp .env.example .env   # adapter si besoin
docker-compose up --build

## Logs et rotation

Les logs FastAPI se trouvent dans `recai-back/logs/`.  
Pour gérer la taille des logs :

1. Installer logrotate sur la machine hôte.  
2. Copier `recai-back/logrotate.conf` dans `/etc/logrotate.d/recai-back`.  
3. Lancer manuellement ou attendre la rotation quotidienne :

   ```bash
   sudo logrotate /etc/logrotate.d/recai-back

   ## Base de données & Migrations

- `make db-up`     : démarre uniquement le service PostgreSQL  
- `make db-migrate`: exécute `alembic upgrade head` dans le container `migrations`  

### Healthcheck

Le service `recai-back` expose `/health`, vérifiable par Docker :
```bash
docker inspect --format='{{json .State.Health}}' infra_recai-back-1


### 4.2 `docs/architecture.md`  
Insère un paragraphe **Flux données & persistance** :

```markdown
### Flux Avatar

1. L’API reçoit une requête de création d’avatar.  
2. L’enregistrement est persisté dans PostgreSQL (table `avatars`).  
3. Les fichiers (images/vidéos) sont écrits dans le volume Docker `data/avatars/{avatar_id}`  
4. Endpoint `/health` permet de vérifier l’état DB & dossier avatars.  
5. Migrations gérées par Alembic via le container `migrations`.

Voici les deux fichiers de documentation mis à jour pour le Sprint 1 :

---

### 📄 `infra/README.md`

````markdown
# infra

Orchestration Docker multi-service pour REC.AI

## Prérequis

- Docker Desktop (ou Colima) installé et démarré
- Projets `recai-front` et `recai-back` clonés côte-à-côte

## Variables d’environnement

Copiez et adaptez le fichier `.env.example` :

```bash
cp .env.example .env
````

## Commandes principales

```bash
# 1. Démarrer PostgreSQL
make db-up

# 2. Exécuter les migrations Alembic
make db-migrate

# 3. Monter tous les services (front, back, postgres, migrations)
make infra-up

# 4. Suivre les logs des services
make infra-logs

# 5. Arrêter et supprimer conteneurs + réseau
make infra-down
```

> **Note** : pour ARM64 (RPi), utilisez
> `make infra-up-arm` / `make infra-down-arm`

## Endpoints utiles

* **Healthcheck** : `GET http://localhost:8000/health`
  Renvoie un JSON `{ "database": "ok", "avatars_dir": true }`
* **Créer un avatar** : `POST http://localhost:8000/avatars`
  Payload JSON `{ "name": "...", "params": { ... } }`
  Renvoie `{ "avatar_id": "<uuid>" }`

## Persistance des avatars

* Les fichiers d’avatars sont écrits dans le volume Docker
  `recai-back/data/avatars/{avatar_id}`
* Ils survivent à un `make infra-down && make infra-up`
* Toute suppression doit se faire **manuellement** dans ce dossier

## Healthcheck & monitoring

Le service `recai-back` déclare un `healthcheck` Docker :

```yaml
healthcheck:
  test: ["CMD-SHELL", "curl -f http://localhost:8000/health || exit 1"]
  interval: 30s
  timeout: 10s
  retries: 3
```

Vous pouvez inspecter l’état :

```bash
docker inspect \
  --format='{{json .State.Health}}' \
  infra_recai-back-1
```

````

---

### 📄 `docs/architecture.md`

```markdown
# Architecture REC.AI

## Vue d’ensemble

REC.AI est une plateforme 100 % offline, composée de :

- **Frontend** : Next.js, servie en local (port 3000)  
- **Backend** : FastAPI, logic TTS et gestion des avatars (port 8000)  
- **Base de données** : PostgreSQL 15 en container  
- **Migrations** : Alembic dans un container dédié  

Tous les services communiquent via un réseau Docker bridge nommé `recai-net`.

## Flux “Créer un avatar”

1. **Client** envoie `POST /avatars` au service FastAPI  
2. **FastAPI** génère un `avatar_id` (UUID), crée le dossier  
   `/app/data/avatars/{avatar_id}` (bind-mount sur l’hôte)  
3. **FastAPI** écrit les fichiers d’avatar dans ce dossier  
4. **FastAPI** persiste l’enregistrement dans PostgreSQL  
   (table `avatars`) via SQLAlchemy  
5. Le client reçoit `{ "avatar_id": "<uuid>" }`

## Persistance & Health

- **Volume avatars** :  
  - Host → `recai-back/data/avatars`  
  - Container → `/app/data/avatars`  
- Les dossiers et fichiers **persistent** malgré l’arrêt/redémarrage  
- **Healthcheck** `GET /health` vérifie :  
  - Connexion SQL (`SELECT 1`)  
  - Existence du dossier `/app/data/avatars`

## Migrations

- Le container **migrations** exécute `alembic upgrade head`  
- Script de migration initial crée la table `avatars`  
- Commandes :  
  ```bash
  make db-up       # monte PostgreSQL
  make db-migrate  # applique migrations
