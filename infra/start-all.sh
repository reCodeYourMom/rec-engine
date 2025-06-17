#!/usr/bin/env bash
# infra/start-all.sh

set -e

# Charge les variables si .env existe
[ -f .env ] && source .env

# Détection du binaire Compose
if command -v docker-compose &> /dev/null; then
  COMPOSE="docker-compose"
elif docker compose version &> /dev/null; then
  COMPOSE="docker compose"
else
  echo "🚨 Impossible de trouver 'docker-compose' ou 'docker compose'."
  echo "   Vérifie que Docker Desktop est installé et que le plugin compose est activé."
  exit 1
fi

echo "🚀 Démarrage de REC.AI (x86/amd64) avec \`$COMPOSE up\`…"
$COMPOSE up --build -d
echo "✅ Services lancés. Pour suivre les logs :"
echo "   $COMPOSE logs -f"
