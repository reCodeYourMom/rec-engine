# infra/Makefile

# Pour macOS / Docker Desktop v2 : on utilise le plugin compose
COMPOSE := $(shell command -v docker-compose > /dev/null && echo docker-compose || echo docker\ compose)

.PHONY: infra-up infra-down infra-logs infra-up-arm infra-down-arm

infra-up:
	$(COMPOSE) up --build -d

infra-down:
	$(COMPOSE) down

infra-logs:
	$(COMPOSE) logs -f

# Pour ARM64 (RPi)
infra-up-arm:
	$(COMPOSE) -f docker-compose.arm64.yml up --build -d

infra-down-arm:
	$(COMPOSE) -f docker-compose.arm64.yml down
