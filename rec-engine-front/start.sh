#!/usr/bin/env bash
set -e

# dev mode
docker build -t recai-front .
docker run --rm -it \
  -v "$(pwd)":/app \
  -p 3000:3000 \
  recai-front
