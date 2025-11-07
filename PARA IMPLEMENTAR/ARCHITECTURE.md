# 🏗️ Arquitetura do Sistema Arkheion com Docker

## 📊 Diagrama de Comunicação

```
┌─────────────────────────────────────────────────────────────┐
│                     AZURE VM (Ubuntu)                        │
│  IP Público: SEU_IP (ex: 20.123.45.67)                      │
│                                                               │
│  ┌────────────────────────────────────────────────────┐     │
│  │         Firewall / Network Security Group          │     │
│  │  Portas Abertas: 80 (HTTP), 443 (HTTPS)           │     │
│  └────────────────┬───────────────────────────────────┘     │
│                   │                                          │
│                   ▼                                          │
│  ┌────────────────────────────────────────────────────┐     │
│  │          Rede Docker: arkheion-net                 │     │
│  │                                                     │     │
│  │  ┌─────────────────────┐                          │     │
│  │  │   Container         │                          │     │
│  │  │   FRONTEND          │                          │     │
│  │  │   (Nginx)           │                          │     │
│  │  │   Porta: 80         │                          │     │
│  │  │                     │                          │     │
│  │  │ • Serve HTML/CSS/JS │                          │     │
│  │  │ • Proxy Reverso     │                          │     │
│  │  └──────────┬──────────┘                          │     │
│  │             │                                       │     │
│  │             │ Requisições para:                    │     │
│  │             │ • /arkheion_api/                     │     │
│  │             │ • /admin/                            │     │
│  │             │ • /static/                           │     │
│  │             │ • /media/                            │     │
│  │             │                                       │     │
│  │             ▼                                       │     │
│  │  ┌─────────────────────┐                          │     │
│  │  │   Container         │                          │     │
│  │  │   BACKEND           │                          │     │
│  │  │   (Django/Python)   │                          │     │
│  │  │   Porta: 8000       │                          │     │
│  │  │                     │                          │     │
│  │  │ • API REST          │                          │     │
│  │  │ • Admin Django      │                          │     │
│  │  │ • Autenticação JWT  │                          │     │
│  │  └──────────┬──────────┘                          │     │
│  │             │                                       │     │
│  │             ▼                                       │     │
│  │  ┌─────────────────────┐                          │     │
│  │  │   Volume Docker     │                          │     │
│  │  │   db_data           │                          │     │
│  │  │                     │                          │     │
│  │  │ /app/data/          │                          │     │
│  │  │ └── db.sqlite3      │                          │     │
│  │  │                     │                          │     │
│  │  └─────────────────────┘                          │     │
│  └────────────────────────────────────────────────────┘     │
└───────────────────────────────────────────────────────────────┘

         ▲
         │
         │ HTTP Request
         │
┌────────┴─────────┐
│   Navegador do   │
│     Usuário      │
│                  │
│ http://IP_VM     │
└──────────────────┘
```

---

## 🔄 Fluxo de Comunicação

### 1️⃣ **Usuário acessa o Frontend**
```
http://20.123.45.67/
         │
         ▼
    Nginx (porta 80)
         │
         ▼
    Serve index.html + assets Vue.js
```

### 2️⃣ **Frontend faz requisição à API**
```
JavaScript no navegador
         │
         ▼
    fetch('/arkheion_api/usuarios/')
         │
         ▼
    Nginx recebe requisição
         │
         ▼
    Nginx faz proxy: http://backend:8000/arkheion_api/usuarios/
         │
         ▼
    Django processa e retorna JSON
         │
         ▼
    Nginx retorna resposta ao navegador
```

### 3️⃣ **Backend acessa Banco de Dados**
```
Django ORM
         │
         ▼
    SQLite em /app/data/db.sqlite3
         │
         ▼
    Volume Docker persistente
```

---

## 🌐 URLs e Portas

### URLs Públicas (acessíveis externamente)
| URL | Destino | Descrição |
|-----|---------|-----------|
| `http://IP_VM/` | Frontend (Nginx) | Aplicação Vue.js |
| `http://IP_VM/admin/` | Backend via Nginx | Django Admin |
| `http://IP_VM/arkheion_api/` | Backend via Nginx | API REST |
| `http://IP_VM:8000/` | Backend direto | Acesso direto (opcional) |

### URLs Internas (dentro da rede Docker)
| URL | Serviço | Descrição |
|-----|---------|-----------|
| `http://backend:8000/` | Backend | Usado pelo Nginx |
| `http://frontend:80/` | Frontend | Não usado normalmente |

---

## 📦 Estrutura de Arquivos no Container

### Container Backend (`/app/`)
```
/app/
├── arkheion/
│   ├── __init__.py
│   ├── settings.py     ← Configurações Django
│   ├── urls.py
│   └── wsgi.py
├── backend/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   └── ...
├── manage.py
├── requirements.txt
└── data/               ← Volume montado aqui
    └── db.sqlite3      ← Banco de dados persistente
```

### Container Frontend (`/usr/share/nginx/html/`)
```
/usr/share/nginx/html/
├── index.html          ← Página principal
├── assets/
│   ├── index-xxx.js    ← JavaScript compilado
│   └── index-xxx.css   ← CSS compilado
└── favicon.ico

/etc/nginx/conf.d/
└── default.conf        ← Configuração do Nginx
```

---

## 🔐 Configuração de Rede na Azure

### Regras de Entrada (Inbound Rules)

| Prioridade | Nome | Porta | Protocolo | Origem | Ação |
|------------|------|-------|-----------|--------|------|
| 100 | Allow-HTTP | 80 | TCP | Any | Permitir |
| 110 | Allow-HTTPS | 443 | TCP | Any | Permitir |
| 120 | Allow-Django-Dev | 8000 | TCP | Any | Permitir (dev) |
| 1000 | default-allow-ssh | 22 | TCP | Any | Permitir |

⚠️ **Nota:** Em produção, remova a regra da porta 8000 e deixe apenas 80 e 443.

---

## 📊 Mapeamento de Portas

### Porta 80 (HTTP)
```
Internet:80 → VM:80 → Container Frontend:80 (Nginx)
                              │
                              └─→ Proxy para → Container Backend:8000
```

### Porta 8000 (Django - Opcional)
```
Internet:8000 → VM:8000 → Container Backend:8000
```

---

## 💾 Persistência de Dados

### Volume `db_data`
- **Tipo:** Named Volume (gerenciado pelo Docker)
- **Localização no host:** `/var/lib/docker/volumes/arkheion_db_data/_data/`
- **Montado em:** `/app/data/` no container backend
- **Conteúdo:** `db.sqlite3` (banco de dados SQLite)

### Vantagens do Volume
- ✅ Dados persistem mesmo se container for removido
- ✅ Backup facilitado
- ✅ Permissões corretas automaticamente

---

## 🚀 Processo de Deploy

```
┌─────────────────┐
│  Docker Hub     │
│                 │
│  Imagens:       │
│  • backend      │
│  • frontend     │
└────────┬────────┘
         │
         │ docker-compose pull
         ▼
┌─────────────────┐
│  Azure VM       │
│                 │
│  1. Pull        │
│  2. Migrate     │
│  3. Up -d       │
└─────────────────┘
```

### Comandos de Deploy
```bash
# 1. Pull das imagens
sudo docker-compose pull

# 2. Executar migrações
sudo docker-compose run --rm backend python3 manage.py migrate

# 3. Subir containers
sudo docker-compose up -d
```

---

## 🔍 Verificação de Saúde (Healthcheck)

### Backend
```yaml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost:8000/"]
  interval: 30s
  timeout: 10s
  retries: 5
```

**O que faz:**
- A cada 30 segundos, verifica se Django responde
- Se falhar 5 vezes consecutivas, marca container como "unhealthy"
- Docker pode reiniciar automaticamente containers não saudáveis

---

## 🔒 Segurança

### Implementada
- ✅ Container backend roda com usuário não-root (`appuser`)
- ✅ Rede isolada entre containers
- ✅ CORS configurado
- ✅ JWT para autenticação

### Recomendações Adicionais
- 🔲 Desabilitar DEBUG em produção
- 🔲 Usar HTTPS (Let's Encrypt)
- 🔲 Configurar ALLOWED_HOSTS específico
- 🔲 Gerar nova SECRET_KEY
- 🔲 Usar PostgreSQL ao invés de SQLite
- 🔲 Implementar rate limiting
- 🔲 Configurar backup automático

---

## 📈 Performance

### Build Multi-Stage (Frontend)
- **Tamanho da imagem builder:** ~800MB (Node.js completo)
- **Tamanho da imagem final:** ~25MB (apenas Nginx + arquivos estáticos)
- **Economia:** ~97% de redução

### Otimizações
- ✅ Cache de camadas Docker
- ✅ `.dockerignore` para excluir arquivos desnecessários
- ✅ Nginx para servir arquivos estáticos
- ✅ Volume persistente para banco de dados

---

## 🎯 Checklist de Deploy

- [ ] IP público da VM anotado
- [ ] Portas 80 e 443 abertas no Azure
- [ ] Docker e Docker Compose instalados
- [ ] Arquivo `.env` configurado
- [ ] Imagens publicadas no Docker Hub
- [ ] `docker-compose pull` executado
- [ ] Migrações aplicadas
- [ ] Containers rodando (`Up` no `docker-compose ps`)
- [ ] Frontend acessível via IP
- [ ] API respondendo
- [ ] Superusuário criado

---

**Documentação criada em:** Novembro de 2025  
**Versão:** 1.0
