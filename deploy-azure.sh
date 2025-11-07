#!/bin/bash
# Script de deploy para Azure VM
# Execute este script na sua VM Azure após instalar Docker e Docker Compose

set -e  # Para em caso de erro

echo "🚀 Iniciando deploy do Arkheion na Azure VM..."

# Cores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 1. Verificar se Docker está instalado
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker não está instalado!${NC}"
    echo "Execute: sudo apt-get update && sudo apt-get install -y docker.io docker-compose"
    exit 1
fi

# 2. Verificar se Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose não está instalado!${NC}"
    echo "Execute: sudo apt-get install -y docker-compose"
    exit 1
fi

# 3. Verificar se arquivo .env existe
if [ ! -f .env ]; then
    echo -e "${YELLOW}⚠️  Arquivo .env não encontrado!${NC}"
    echo "Copiando .env.azure.example para .env..."
    cp .env.azure.example .env
    echo -e "${YELLOW}⚠️  IMPORTANTE: Edite o arquivo .env e configure o AZURE_VM_IP!${NC}"
    echo "Execute: nano .env"
    exit 1
fi

# 4. Obter IP público da VM automaticamente
echo -e "${YELLOW}📡 Detectando IP público da VM...${NC}"
VM_IP=$(curl -s ifconfig.me || curl -s icanhazip.com || echo "")
if [ -z "$VM_IP" ]; then
    echo -e "${RED}❌ Não foi possível detectar o IP público automaticamente${NC}"
    echo "Configure manualmente no arquivo .env"
else
    echo -e "${GREEN}✅ IP público detectado: $VM_IP${NC}"
    # Atualiza o arquivo .env se necessário
    if grep -q "AZURE_VM_IP=seu_ip_publico_aqui" .env; then
        sed -i "s/AZURE_VM_IP=seu_ip_publico_aqui/AZURE_VM_IP=$VM_IP/" .env
        echo -e "${GREEN}✅ IP atualizado no arquivo .env${NC}"
    fi
fi

# 5. Parar containers antigos se existirem
echo -e "${YELLOW}🛑 Parando containers antigos...${NC}"
sudo docker-compose down || true

# 6. Fazer pull das imagens do Docker Hub
echo -e "${YELLOW}📥 Baixando imagens do Docker Hub...${NC}"
sudo docker-compose pull

# 7. Executar migrações do banco de dados
echo -e "${YELLOW}🗄️  Executando migrações do banco de dados...${NC}"
sudo docker-compose run --rm backend python3 manage.py migrate

# 8. Criar superusuário (opcional, comentado por padrão)
# echo -e "${YELLOW}👤 Criar superusuário Django?${NC}"
# sudo docker-compose run --rm backend python3 manage.py createsuperuser

# 9. Iniciar os containers
echo -e "${YELLOW}🚀 Iniciando containers...${NC}"
sudo docker-compose up -d

# 10. Verificar status
echo -e "${YELLOW}🔍 Verificando status dos containers...${NC}"
sleep 5
sudo docker-compose ps

# 11. Verificar logs
echo -e "${YELLOW}📋 Últimas linhas dos logs:${NC}"
sudo docker-compose logs --tail=20

# 12. Exibir informações finais
echo ""
echo -e "${GREEN}✅ Deploy concluído!${NC}"
echo ""
echo -e "${GREEN}📍 Acesse o sistema em:${NC}"
echo -e "   Frontend: http://$VM_IP"
echo -e "   Admin:    http://$VM_IP/admin/"
echo ""
echo -e "${YELLOW}📝 Comandos úteis:${NC}"
echo -e "   Ver logs:        sudo docker-compose logs -f"
echo -e "   Parar:           sudo docker-compose stop"
echo -e "   Reiniciar:       sudo docker-compose restart"
echo -e "   Status:          sudo docker-compose ps"
echo -e "   Remover tudo:    sudo docker-compose down -v"
echo ""
