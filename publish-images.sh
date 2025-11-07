#!/bin/bash
set -e

# Lê a versão do arquivo VERSION
if [ ! -f VERSION ]; then
  echo "Arquivo VERSION não encontrado!" >&2
  exit 1
fi
VERSION=$(cat VERSION | tr -d ' \n')

# Nomes das imagens
BACKEND_IMG=lucaspinheirocosta/arkheion-backend
FRONTEND_IMG=lucaspinheirocosta/arkheion-frontend

# Build das imagens (com Docker Compose)
echo "[1/5] Buildando imagens com Docker Compose..."
docker-compose build

echo "[2/5] Tag extra para backend: $BACKEND_IMG:$VERSION"
docker tag $BACKEND_IMG:latest $BACKEND_IMG:$VERSION

echo "[3/5] Tag extra para frontend: $FRONTEND_IMG:$VERSION"
docker tag $FRONTEND_IMG:latest $FRONTEND_IMG:$VERSION

echo "[4/5] Publicando backend: latest e $VERSION"
docker push $BACKEND_IMG:latest
docker push $BACKEND_IMG:$VERSION

echo "[5/5] Publicando frontend: latest e $VERSION"
docker push $FRONTEND_IMG:latest
docker push $FRONTEND_IMG:$VERSION

echo "✅ Imagens publicadas com tags: latest e $VERSION"
