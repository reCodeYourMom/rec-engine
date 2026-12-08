# infra

Multi-service Docker orchestration for REC.AI

## Prerequisites

- Docker & Docker-Compose installed
- `recai-front` and `recai-back` projects cloned side by side

## Launch

```bash
cp .env.example .env   # adjust if needed
docker-compose up --build

## Logs and rotation

FastAPI logs are located in `recai-back/logs/`.  
To manage log size:

1. Install logrotate on the host machine.  
2. Copy `recai-back/logrotate.conf` to `/etc/logrotate.d/recai-back`.  
3. Run it manually or wait for the daily rotation:

   ```bash
   sudo logrotate /etc/logrotate.d/recai-back

   ## Database & Migrations

- `make db-up`     : starts only the PostgreSQL service  
- `make db-migrate`: runs `alembic upgrade head` in the `migrations` container  

### Healthcheck

The `recai-back` service exposes `/health`, which Docker can check:
```bash
docker inspect --format='{{json .State.Health}}' infra_recai-back-1


### 4.2 `docs/architecture.md`  
Insert a **Data flow & persistence** paragraph:

```markdown
### Avatar flow

1. The API receives an avatar creation request.  
2. The record is persisted in PostgreSQL (`avatars` table).  
3. The files (images/videos) are written to the Docker volume `data/avatars/{avatar_id}`  
4. The `/health` endpoint lets you check the status of the DB & avatars folder.  
5. Migrations are handled by Alembic via the `migrations` container.

Here are the two documentation files updated for Sprint 1:

---

### 📄 `infra/README.md`

````markdown
# infra

Multi-service Docker orchestration for REC.AI

## Prerequisites

- Docker Desktop (or Colima) installed and running
- `recai-front` and `recai-back` projects cloned side by side

## Environment variables

Copy and adjust the `.env.example` file:

```bash
cp .env.example .env
````

## Main commands

```bash
# 1. Start PostgreSQL
make db-up

# 2. Run the Alembic migrations
make db-migrate

# 3. Bring up all services (front, back, postgres, migrations)
make infra-up

# 4. Follow the service logs
make infra-logs

# 5. Stop and remove containers + network
make infra-down
```

> **Note**: for ARM64 (RPi), use
> `make infra-up-arm` / `make infra-down-arm`

## Useful endpoints

* **Healthcheck**: `GET http://localhost:8000/health`
  Returns a JSON `{ "database": "ok", "avatars_dir": true }`
* **Create an avatar**: `POST http://localhost:8000/avatars`
  JSON payload `{ "name": "...", "params": { ... } }`
  Returns `{ "avatar_id": "<uuid>" }`

## Avatar persistence

* Avatar files are written to the Docker volume
  `recai-back/data/avatars/{avatar_id}`
* They survive a `make infra-down && make infra-up`
* Any deletion must be done **manually** in this folder

## Healthcheck & monitoring

The `recai-back` service declares a Docker `healthcheck`:

```yaml
healthcheck:
  test: ["CMD-SHELL", "curl -f http://localhost:8000/health || exit 1"]
  interval: 30s
  timeout: 10s
  retries: 3
```

You can inspect its status:

```bash
docker inspect \
  --format='{{json .State.Health}}' \
  infra_recai-back-1
```

````

---

### 📄 `docs/architecture.md`

```markdown
# REC.AI Architecture

## Overview

REC.AI is a 100% offline platform, made up of:

- **Frontend**: Next.js, served locally (port 3000)  
- **Backend**: FastAPI, TTS logic and avatar management (port 8000)  
- **Database**: PostgreSQL 15 in a container  
- **Migrations**: Alembic in a dedicated container  

All services communicate over a Docker bridge network named `recai-net`.

## "Create an avatar" flow

1. **Client** sends `POST /avatars` to the FastAPI service  
2. **FastAPI** generates an `avatar_id` (UUID) and creates the folder  
   `/app/data/avatars/{avatar_id}` (bind-mounted on the host)  
3. **FastAPI** writes the avatar files to this folder  
4. **FastAPI** persists the record in PostgreSQL  
   (`avatars` table) via SQLAlchemy  
5. The client receives `{ "avatar_id": "<uuid>" }`

## Persistence & Health

- **Avatars volume**:  
  - Host → `recai-back/data/avatars`  
  - Container → `/app/data/avatars`  
- Folders and files **persist** across stops/restarts  
- **Healthcheck** `GET /health` checks:  
  - SQL connection (`SELECT 1`)  
  - That the `/app/data/avatars` folder exists

## Migrations

- The **migrations** container runs `alembic upgrade head`  
- The initial migration script creates the `avatars` table  
- Commands:  
  ```bash
  make db-up       # starts PostgreSQL
  make db-migrate  # applies migrations
