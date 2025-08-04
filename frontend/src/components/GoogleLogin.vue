<template>
  <div class="google-login">
    <button @click="initiateGoogleLogin" class="button is-light is-fullwidth" :disabled="loading">
      <span class="icon">
        <svg width="18" height="18" viewBox="0 0 24 24">
          <path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>
          <path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
          <path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/>
          <path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/>
        </svg>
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
import { useAuthStore } from '@/stores/auth.store'

const router = useRouter()
const authStore = useAuthStore()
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
      await authStore.loginWithGoogle({ code })
      
      console.log('✅ Login com Google bem-sucedido!')
      
      // Limpar URL
      window.history.replaceState({}, document.title, window.location.pathname)
      
      // Redirecionar para dashboard
      await router.push('/personagens')
      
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

<style scoped>
.google-login {
  margin-top: 1rem;
}

.button {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.icon svg {
  width: 18px;
  height: 18px;
}
</style>
