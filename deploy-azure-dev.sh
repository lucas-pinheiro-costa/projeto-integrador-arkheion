#!/bin/bash
# Script de deploy ambiente dev para Azure VM
# Executar este script na VM Azure após instalar Docker e Docker Compose

set -e  # Para em caso de erro

echo "🚀 Iniciando deploy do Arkheion na Azure VM (ambiente de desenvolvimento)..."

# Cores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 1. Verifica se Docker está instalado
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker não está instalado!${NC}"
    echo "Execute: sudo apt-get update && sudo apt-get install -y docker.io docker-compose"
    exit 1
fi

# 2. Verifica se Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose não está instalado!${NC}"
    echo "Execute: sudo apt-get install -y docker-compose"
    exit 1
fi

# 3. Verifica se o repositório está clonado (assumindo que o script esteja na raiz do repositório)
if [ ! -f ./arkheion/manage.py ]; then
    echo "ERRO: Repositório não parece estar completo."
    echo "Clone o repositório completo e rode este script de dentro dele."
    exit 1
fi

# 4. Verifica arquivo .env
if [ ! -f .env ]; then
    echo "⚠️  Arquivo .env não encontrado! Copiando template..."
    cp .env.azure.arkheion.dev .env
    echo "✅ Arquivo .env criado."
fi

# 5. Para containers antigos
echo "🛑 Parando containers antigos..."
sudo docker-compose down || true

# 6. Constrói as imagens (em vez de 'pull')
echo "🛠️ Construindo imagens de desenvolvimento..."
sudo docker-compose build

# 7. Executa migrações do banco de dados
echo "🗄️  Executando migrações do banco de dados..."
sudo docker-compose run --rm backend python3 manage.py migrate

# 8. Inicia os containers
echo "🚀 Iniciando containers em modo 'detached'..."
sudo docker-compose up -d

echo "✅ Setup de desenvolvimento concluído!"
echo "Frontend: http://$(cat .env | grep AZURE_VM_IP | cut -d= -f2):5173"
echo "Backend: http://$(cat .env | grep AZURE_VM_IP | cut -d= -f2):8000"
echo "Admin: http://$(cat .env | grep AZURE_VM_IP | cut -d= -f2):8000/admin/"