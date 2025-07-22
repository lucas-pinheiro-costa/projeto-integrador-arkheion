# 🔧 Implementação Frontend - Google OAuth2

## ⚠️ **PROBLEMAS CORRIGIDOS**

### 1. **URI de Redirecionamento Corrigida**
- ❌ **Antes**: `http://localhost:5173/arkheion_api/auth/google/callback`
- ✅ **Agora**: `http://localhost:5173/auth/google/callback`

**Explicação**: O Google deve redirecionar para o FRONTEND, não para o backend!

### 2. **Fluxo Correto de Autenticação**

```mermaid
sequenceDiagram
    participant User as Usuário
    participant Frontend as Frontend Vue
    participant Google as Google OAuth
    participant Backend as Backend Arkheion
    
    User->>Frontend: Clica "Login com Google"
    Frontend->>Google: Redireciona para OAuth
    Google->>User: Solicita autorização
    User->>Google: Autoriza aplicação
    Google->>Frontend: Redireciona com código
    Frontend->>Backend: POST /arkheion_api/auth/google/ {code}
    Backend->>Google: Troca código por tokens
    Google->>Backend: Retorna access_token
    Backend->>Google: Busca dados do usuário
    Google->>Backend: Retorna dados do usuário
    Backend->>Backend: Cria/atualiza usuário
    Backend->>Frontend: Retorna JWT tokens Arkheion
    Frontend->>Frontend: Salva tokens e redireciona
```

## 🛠️ **Implementação Correta no Frontend**

### 1. **Componente de Login (GoogleLogin.vue)**

```vue
<template>
  <div class="google-login">
    <button @click="initiateGoogleLogin" class="button is-light" :disabled="loading">
      <span class="icon">
        <img src="/google-icon.svg" alt="Google" width="20" height="20" />
      </span>
      <span>{{ loading ? 'Processando...' : 'Entrar com Google' }}</span>
    </button>
    
    <div v-if="error" class="notification is-danger is-light mt-3">
      {{ error }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { authService } from '@/services/auth.service'

const router = useRouter()
const loading = ref(false)
const error = ref('')

// Configuração do Google OAuth
const GOOGLE_CONFIG = {
  client_id: '275673449727-psjm101pfgjda3opri2pdt980ejunj8e.apps.googleusercontent.com',
  redirect_uri: 'http://localhost:5173/auth/google/callback',
  scope: 'openid email profile',
  response_type: 'code',
  access_type: 'offline'
}

// Iniciar processo de login com Google
const initiateGoogleLogin = () => {
  const params = new URLSearchParams(GOOGLE_CONFIG)
  const googleUrl = `https://accounts.google.com/o/oauth2/v2/auth?${params}`
  window.location.href = googleUrl
}

// Processar callback do Google (se estiver na página de callback)
const handleGoogleCallback = async () => {
  const urlParams = new URLSearchParams(window.location.search)
  const code = urlParams.get('code')
  const errorParam = urlParams.get('error')
  
  if (errorParam) {
    error.value = 'Autorização cancelada pelo usuário'
    return
  }
  
  if (code) {
    loading.value = true
    error.value = ''
    
    try {
      console.log('📥 Código recebido do Google, enviando para backend...')
      const authData = await authService.loginWithGoogle({ code })
      
      console.log('✅ Login com Google bem-sucedido!')
      
      // Limpar URL
      window.history.replaceState({}, document.title, window.location.pathname)
      
      // Redirecionar para dashboard
      await router.push('/dashboard')
      
    } catch (err: any) {
      console.error('❌ Erro no login com Google:', err)
      error.value = err.message || 'Erro ao fazer login com Google'
    } finally {
      loading.value = false
    }
  }
}

// Verificar se está na página de callback
onMounted(() => {
  if (window.location.pathname === '/auth/google/callback') {
    handleGoogleCallback()
  }
})
</script>
```

### 2. **Configurar Rota de Callback**

```typescript
// router/index.ts
import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  // ... outras rotas
  {
    path: '/auth/google/callback',
    component: () => import('@/components/GoogleLogin.vue'),
    name: 'GoogleCallback'
  }
]
```

### 3. **Atualizar AuthService**

```typescript
// services/auth.service.ts
export interface GoogleLoginData {
  code: string;
}

const authService = {
  // ... outros métodos

  async loginWithGoogle(googleData: GoogleLoginData): Promise<LoginResponse> {
    try {
      console.log('🔑 Enviando código para backend Arkheion...')
      
      const response = await axios.post('/arkheion_api/auth/google/', googleData)
      const authData = response.data
      
      // Salvar tokens
      localStorage.setItem('access_token', authData.access)
      localStorage.setItem('refresh_token', authData.refresh)
      localStorage.setItem('userInfo', JSON.stringify(authData.user))
      
      console.log('✅ Tokens salvos, usuário autenticado!')
      return authData
      
    } catch (error: any) {
      console.error('❌ Erro no login com Google:', error.response?.data || error.message)
      throw new Error(error.response?.data?.detail || 'Erro ao fazer login com Google')
    }
  }
}
```

## 🎯 **Configuração no Google Cloud Console**

### URIs de Redirecionamento Autorizadas:
```
http://localhost:5173/auth/google/callback
```

### Origens JavaScript Autorizadas:
```
http://localhost:5173
```

## ✅ **Teste Completo**

1. **Usuário clica em "Entrar com Google"**
2. **Redireciona para**: `https://accounts.google.com/o/oauth2/v2/auth?client_id=...`
3. **Google redireciona para**: `http://localhost:5173/auth/google/callback?code=...`
4. **Frontend extrai código e envia para**: `POST /arkheion_api/auth/google/`
5. **Backend retorna**: JWT tokens do Arkheion
6. **Frontend salva tokens** e redireciona para dashboard

## 🔒 **Melhorias de Segurança Implementadas**

- ✅ Verificação de email verificado pelo Google
- ✅ Timeouts nas requisições HTTP
- ✅ Logging detalhado para debugging
- ✅ Senhas aleatórias fortes para usuários Google
- ✅ Tratamento robusto de erros
- ✅ Validação completa de dados
