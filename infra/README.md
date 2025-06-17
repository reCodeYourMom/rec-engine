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
