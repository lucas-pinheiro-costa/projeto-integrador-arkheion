# 🚀 Guia Completo de Deploy na Azure VM

## 📋 Pré-requisitos

1. **VM criada na Azure** (Ubuntu 20.04 ou superior recomendado)
2. **IP Público** atribuído à VM
3. **Acesso SSH** à VM

---

## 🔧 Passo 1: Configurar Portas de Rede na Azure

### No Portal Azure:

1. Acesse sua VM
2. Vá em **Rede** (Networking)
3. Clique em **Adicionar regra de porta de entrada** (Add inbound port rule)
4. Adicione as seguintes regras:

#### Regra 1: HTTP
- **Porta de destino**: 80
- **Protocolo**: TCP
- **Prioridade**: 100
- **Nome**: Allow-HTTP
- **Descrição**: Permitir tráfego HTTP para Nginx

#### Regra 2: HTTPS (Opcional, para futuro)
- **Porta de destino**: 443
- **Protocolo**: TCP
- **Prioridade**: 110
- **Nome**: Allow-HTTPS
- **Descrição**: Permitir tráfego HTTPS

#### Regra 3: Django Dev (Opcional, apenas para testes)
- **Porta de destino**: 8000
- **Protocolo**: TCP
- **Prioridade**: 120
- **Nome**: Allow-Django-Dev
- **Descrição**: Acesso direto ao Django (remover em produção)

---

## 🖥️ Passo 2: Conectar à VM via SSH

```bash
ssh seu_usuario@SEU_IP_PUBLICO
```

Substitua `SEU_IP_PUBLICO` pelo IP da sua VM (ex: 20.123.45.67)

---

## 📦 Passo 3: Instalar Docker e Docker Compose na VM

```bash
# Atualizar sistema
sudo apt-get update
sudo apt-get upgrade -y

# Instalar Docker
sudo apt-get install -y docker.io

# Instalar Docker Compose
sudo apt-get install -y docker-compose

# Adicionar seu usuário ao grupo docker (opcional, para não usar sudo)
sudo usermod -aG docker $USER

# Verificar instalação
docker --version
docker-compose --version

# Reiniciar sessão para aplicar permissões (se adicionou ao grupo)
# exit e conecte novamente via SSH
```

---

## 📥 Passo 4: Clonar o Repositório (ou copiar arquivos)

### Opção A: Clonar do GitHub

```bash
# Instalar Git se necessário
sudo apt-get install -y git

# Clonar repositório
git clone https://github.com/tads-cnat/Arkheion.git
cd Arkheion
```

### Opção B: Copiar apenas arquivos necessários

Se você já publicou as imagens no Docker Hub, precisa apenas destes arquivos:
- `docker-compose.yml`
- `.env.azure.example` (renomeie para `.env`)
- `deploy-azure.sh`

```bash
# Criar diretório
mkdir -p ~/arkheion
cd ~/arkheion

# Copiar arquivos via SCP do seu computador local
# Execute no seu PC (não na VM):
scp docker-compose.yml seu_usuario@SEU_IP_PUBLICO:~/arkheion/
scp .env.azure.example seu_usuario@SEU_IP_PUBLICO:~/arkheion/
scp deploy-azure.sh seu_usuario@SEU_IP_PUBLICO:~/arkheion/
```

---

## ⚙️ Passo 5: Configurar Variáveis de Ambiente

```bash
# Copiar arquivo de exemplo
cp .env.azure.example .env

# Editar arquivo .env
nano .env
```

### Conteúdo do `.env`:

```bash
# Substitua pelo IP público da sua VM
AZURE_VM_IP=SEU_IP_PUBLICO_AQUI

DJANGO_SETTINGS_MODULE=arkheion.settings
PYTHONPATH=/app
SQLITE_DB_PATH=/app/data/db.sqlite3
```

**Exemplo real:**
```bash
AZURE_VM_IP=20.123.45.67
```

Salve com `Ctrl+O`, `Enter`, `Ctrl+X`

---

## 🚀 Passo 6: Executar o Deploy

### Opção A: Usando o script automático (recomendado)

```bash
# Tornar executável
chmod +x deploy-azure.sh

# Executar deploy
sudo ./deploy-azure.sh
```

### Opção B: Manualmente

```bash
# 1. Baixar imagens
sudo docker-compose pull

# 2. Executar migrações
sudo docker-compose run --rm backend python3 manage.py migrate

# 3. Criar superusuário (opcional)
sudo docker-compose run --rm backend python3 manage.py createsuperuser

# 4. Iniciar containers
sudo docker-compose up -d

# 5. Verificar status
sudo docker-compose ps
```

---

## 🌐 Passo 7: Acessar o Sistema

Abra o navegador e acesse:

- **Frontend (aplicação principal)**: `http://SEU_IP_PUBLICO`
- **Admin Django**: `http://SEU_IP_PUBLICO/admin/`
- **API (teste direto)**: `http://SEU_IP_PUBLICO:8000/arkheion_api/`

**Exemplo:**
- Frontend: `http://20.123.45.67`
- Admin: `http://20.123.45.67/admin/`

---

## 🔍 Comandos Úteis

### Verificar logs em tempo real
```bash
sudo docker-compose logs -f
```

### Ver logs de um serviço específico
```bash
sudo docker-compose logs -f backend
sudo docker-compose logs -f frontend
```

### Parar containers
```bash
sudo docker-compose stop
```

### Reiniciar containers
```bash
sudo docker-compose restart
```

### Ver status dos containers
```bash
sudo docker-compose ps
```

### Executar comandos Django
```bash
# Criar superusuário
sudo docker-compose exec backend python3 manage.py createsuperuser

# Executar migrações
sudo docker-compose exec backend python3 manage.py migrate

# Coletar arquivos estáticos
sudo docker-compose exec backend python3 manage.py collectstatic --noinput
```

### Acessar shell do container
```bash
sudo docker-compose exec backend bash
sudo docker-compose exec frontend sh
```

### Remover tudo (CUIDADO: apaga banco de dados!)
```bash
sudo docker-compose down -v
```

---

## 🐛 Troubleshooting

### Problema: Não consigo acessar o site

**Solução:**
1. Verifique se as portas estão abertas no Azure
2. Verifique se os containers estão rodando: `sudo docker-compose ps`
3. Verifique os logs: `sudo docker-compose logs`

### Problema: Erro 502 Bad Gateway

**Solução:**
- O backend pode não estar respondendo
- Verifique: `sudo docker-compose logs backend`
- Reinicie: `sudo docker-compose restart backend`

### Problema: Frontend carrega mas API não funciona

**Solução:**
1. Verifique se o backend está rodando: `sudo docker-compose ps`
2. Teste o backend diretamente: `http://SEU_IP:8000/admin/`
3. Verifique CORS no arquivo `settings.py`

### Problema: Banco de dados vazio

**Solução:**
```bash
# Executar migrações
sudo docker-compose exec backend python3 manage.py migrate

# Criar superusuário
sudo docker-compose exec backend python3 manage.py createsuperuser
```

---

## 🔒 Segurança para Produção

Antes de usar em produção real, faça estas alterações:

### 1. Desabilitar DEBUG no Django
No `settings.py`:
```python
DEBUG = False
```

### 2. Configurar ALLOWED_HOSTS específico
```python
ALLOWED_HOSTS = ['SEU_IP_PUBLICO', 'seu-dominio.com']
```

### 3. Gerar nova SECRET_KEY
```python
SECRET_KEY = 'sua-chave-secreta-nova-aqui'
```

### 4. Usar banco de dados PostgreSQL
Substitua SQLite por PostgreSQL para melhor performance

### 5. Configurar HTTPS
Use Let's Encrypt com Nginx para SSL/TLS

### 6. Remover porta 8000 das regras de firewall
Deixe apenas 80 e 443 abertas

---

## 📊 Monitoramento

### Verificar uso de recursos
```bash
# CPU e memória dos containers
sudo docker stats

# Espaço em disco
df -h

# Tamanho dos volumes
sudo docker system df
```

### Ver todos os containers (incluindo parados)
```bash
sudo docker ps -a
```

---

## 🔄 Atualizar Aplicação

Quando publicar novas versões das imagens:

```bash
# 1. Baixar novas imagens
sudo docker-compose pull

# 2. Recriar containers
sudo docker-compose up -d

# 3. Executar migrações (se houver)
sudo docker-compose exec backend python3 manage.py migrate
```

---

## 📞 Suporte

Em caso de dúvidas:
1. Verifique os logs: `sudo docker-compose logs -f`
2. Verifique o status: `sudo docker-compose ps`
3. Consulte a documentação do Docker
4. Entre em contato com a equipe de desenvolvimento

---

## ✅ Checklist Final

- [ ] VM criada na Azure
- [ ] IP público atribuído
- [ ] Portas 80 e 443 abertas no firewall
- [ ] Docker e Docker Compose instalados
- [ ] Arquivo `.env` configurado com IP correto
- [ ] Containers rodando (`docker-compose ps` mostra "Up")
- [ ] Frontend acessível via navegador
- [ ] Backend respondendo em `/admin/`
- [ ] Migrações executadas
- [ ] Superusuário criado

**Boa sorte com o deploy! 🚀**
