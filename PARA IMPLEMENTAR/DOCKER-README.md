# Docker Setup - Arkheion

Este documento explica como construir, executar e publicar as imagens Docker do projeto Arkheion.

## Estrutura dos Arquivos

- **arkheion/Dockerfile.backend** - Dockerfile para o backend Django
- **frontend/Dockerfile.frontend** - Dockerfile para o frontend Vue.js
- **docker-compose.yml** - Orquestração dos containers
- **frontend/nginx.conf** - Configuração do Nginx para proxy reverso

## Pré-requisitos

- Docker instalado
- Docker Compose instalado

## Como Usar Localmente

### 1. Construir e executar todos os serviços:

```bash
docker-compose up --build
```

### 2. Executar em background:

```bash
docker-compose up -d
```

### 3. Ver logs:

```bash
docker-compose logs -f
```

### 4. Parar os serviços:

```bash
docker-compose down
```

### 5. Parar e remover volumes (apaga o banco de dados):

```bash
docker-compose down -v
```

## Acessar a Aplicação

Após iniciar os containers:

- **Frontend**: http://localhost
- **Backend**: http://localhost:8000
- **Admin Django**: http://localhost/admin/

## Publicar no Docker Hub

### 1. Login no Docker Hub:

```bash
docker login
```

### 2. Construir as imagens:

```bash
docker-compose build
```

### 3. Fazer push das imagens:

```bash
docker-compose push
```

Ou manualmente:

```bash
docker push lucaspinheirocosta/arkheion-backend:latest
docker push lucaspinheirocosta/arkheion-frontend:latest
```

## Usar na VM Azure

### 1. Na VM, fazer pull das imagens:

```bash
docker pull lucaspinheirocosta/arkheion-backend:latest
docker pull lucaspinheirocosta/arkheion-frontend:latest
```

### 2. Copiar o docker-compose.yml para a VM

### 3. Executar na VM:

```bash
docker-compose up -d
```

### 4. Verificar status:

```bash
docker-compose ps
```

## Configurações Importantes

### Backend (Django)

- Porta: 8000
- Banco de dados: SQLite em volume persistente `db_data`
- Healthcheck: verifica se o servidor está respondendo a cada 30s
- Usuário não-root: `appuser` para segurança

### Frontend (Nginx)

- Porta: 80
- Build multi-stage para otimizar tamanho
- Proxy reverso para `/arkheion_api/`, `/admin/`, `/static/`, `/media/`
- Imagem final: ~20MB

### Rede

- Ambos os serviços estão na rede `arkheion-net`
- Frontend pode acessar backend via hostname `backend`

## Migrações do Banco de Dados

Na primeira execução, execute as migrações:

```bash
docker-compose exec backend python3 manage.py migrate
```

## Criar Superusuário

```bash
docker-compose exec backend python3 manage.py createsuperuser
```

## Troubleshooting

### Erro de permissão no banco de dados:

Verifique se o volume `db_data` tem as permissões corretas.

### Frontend não consegue acessar backend:

Verifique se a configuração do nginx.conf está correta e se o backend está rodando.

### Porta já em uso:

Altere as portas no docker-compose.yml se 80 ou 8000 já estiverem em uso.
