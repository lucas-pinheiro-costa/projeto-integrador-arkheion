#!/bin/bash

# Script de deploy para produção
# Uso: ./deploy.sh

set -e

echo "🚀 Iniciando deploy de produção..."

# Verificar se o arquivo .env.prod existe
if [ ! -f .env.prod ]; then
    echo "❌ Arquivo .env.prod não encontrado!"
    echo "   Copie .env.prod.example para .env.prod e configure as variáveis"
    exit 1
fi

# Fazer backup do banco (se existir)
echo "📦 Fazendo backup do banco..."
docker compose -f docker-compose.prod.yml exec db pg_dump -U arkheion_user arkheion_prod > backup_$(date +%Y%m%d_%H%M%S).sql 2>/dev/null || echo "   Banco não existe ainda, continuando..."

# Parar containers antigos
echo "🛑 Parando containers antigos..."
docker compose -f docker-compose.prod.yml down

# Fazer build das imagens
echo "🔨 Fazendo build das imagens..."
docker compose -f docker-compose.prod.yml build --no-cache

# Subir os serviços
echo "🚀 Subindo serviços..."
docker compose -f docker-compose.prod.yml up -d

# Aguardar o banco estar pronto
echo "⏳ Aguardando banco de dados..."
sleep 10

# Executar migrações
echo "🗃️  Executando migrações..."
docker compose -f docker-compose.prod.yml exec backend python manage.py migrate

# Coletar arquivos estáticos
echo "📁 Coletando arquivos estáticos..."
docker compose -f docker-compose.prod.yml exec backend python manage.py collectstatic --noinput

# Verificar se tudo está funcionando
echo "🔍 Verificando saúde dos serviços..."
sleep 5

if curl -f http://localhost/health > /dev/null 2>&1; then
    echo "✅ Deploy concluído com sucesso!"
    echo "🌐 Aplicação disponível em: http://localhost"
    echo "🔧 Admin Django: http://localhost/admin/"
    echo "📚 Swagger: http://localhost/swagger/"
else
    echo "❌ Algo deu errado! Verificando logs..."
    docker compose -f docker-compose.prod.yml logs --tail=50
fi

echo ""
echo "📊 Status dos containers:"
docker compose -f docker-compose.prod.yml ps