# infra

Orchestration Docker multi-service pour **REC ENGINE**

## Prérequis

- Docker Desktop (ou Colima) installé et démarré
- Projets `rec-engine-front` et `rec-engine-back` clonés côte-à-côte

## Variables d'environnement

Copiez et adaptez le fichier `.env.example` :

```bash
cp .env.example .env
```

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
* **Créer un clone** : `POST http://localhost:8000/clone`
  Upload vidéo HD (≥2min) pour extraction look + voice

## Persistance des données

* Les fichiers d'avatars sont écrits dans le volume Docker
  `rec-engine-back/data/avatars/{avatar_id}`
* Les clones sont stockés dans `rec-engine-back/data/clones/{clone_id}`
* Les données survivent à un `make infra-down && make infra-up`
* Toute suppression doit se faire **manuellement** dans ces dossiers

## Healthcheck & monitoring

Le service `rec-engine-back` déclare un `healthcheck` Docker :

```yaml
healthcheck:
  test: ["CMD-SHELL", "curl -f http://localhost:8000/health || exit 1"]
  interval: 30s
  timeout: 10s
  retries: 3
```

Vous pouvez inspecter l'état :

```bash
docker inspect \
  --format='{{json .State.Health}}' \
  infra_rec-engine-back_1
```

## Logs et rotation

Les logs FastAPI se trouvent dans `rec-engine-back/logs/`.
Pour gérer la taille des logs, vous pouvez utiliser logrotate sur la machine hôte.
