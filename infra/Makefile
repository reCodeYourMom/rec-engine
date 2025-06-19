.PHONY: infra-up infra-down infra-logs db-up db-migrate clean-avatars infra-up-arm infra-down-arm

# Orchestration complète
infra-up:
	docker compose up --build -d

infra-down:
	docker compose down

infra-logs:
	docker compose logs -f

# Base de données
db-up:
	docker compose up -d postgres

db-migrate:
	docker compose run --rm migrations

# ARM64 (RPi)
infra-up-arm:
	docker compose -f docker-compose.arm64.yml up --build -d

infra-down-arm:
	docker compose -f docker-compose.arm64.yml down
