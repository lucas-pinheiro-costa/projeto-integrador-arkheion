<template>
  <div class="google-callback">
    <div class="container has-text-centered">
      <div class="section">
        <div v-if="loading" class="box">
          <div class="has-text-centered">
            <div class="lds-ring">
              <div></div>
              <div></div>
              <div></div>
              <div></div>
            </div>
            <p class="mt-4">{{ statusMessage }}</p>
          </div>
        </div>
        
        <div v-if="error" class="notification is-danger">
          <strong>Erro no login com Google:</strong><br>
          {{ error }}
          <br><br>
          <button @click="goHome" class="button is-light">
            Voltar ao início
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '@/stores/auth.store'
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const authStore = useAuthStore()
const loading = ref(true)
const error = ref('')
const statusMessage = ref('Processando login com Google...')

const goHome = () => {
  router.push('/')
}

// Processar callback do Google
const handleGoogleCallback = async () => {
  const urlParams = new URLSearchParams(window.location.search)
  const code = urlParams.get('code')
  const errorParam = urlParams.get('error')
  
  console.log('📥 GoogleCallback: Processando callback do Google...')
  console.log('📋 GoogleCallback: Parâmetros da URL:', { code: !!code, error: errorParam })
  
  if (errorParam) {
    console.log('❌ GoogleCallback: Erro na autorização:', errorParam)
    error.value = 'Autorização cancelada pelo usuário ou erro na autorização'
    loading.value = false
    return
  }
  
  if (!code) {
    console.log('❌ GoogleCallback: Código de autorização não encontrado')
    error.value = 'Código de autorização não encontrado na URL'
    loading.value = false
    return
  }
  
  try {
    statusMessage.value = 'Validando com o Google...'
    console.log('🔑 GoogleCallback: Enviando código para o backend...')
    
    // Incluir a URL de redirecionamento usada na autorização
    const redirect_uri = `${window.location.origin}/auth/google/callback`
    
    await authStore.loginWithGoogle({
      code,
      redirect_uri
    })
    
    console.log('✅ GoogleCallback: Login realizado com sucesso!')
    console.log('👤 GoogleCallback: Usuário logado:', authStore.user)
    console.log('🔐 GoogleCallback: Estado de login:', authStore.isLoggedIn)
    
    statusMessage.value = 'Login realizado com sucesso! Redirecionando...'
    
    // Pequeno delay para mostrar a mensagem de sucesso
    setTimeout(async () => {
      // Forçar atualização dos dados do usuário
      await authStore.refreshUserData()
      
      // Verificar se tem URL de retorno salva
      const returnUrl = authStore.returnUrl || '/personagens'
      console.log('🔄 GoogleCallback: Redirecionando para:', returnUrl)
      
      // Limpar URL de retorno
      authStore.returnUrl = null
      
      // Redirecionar
      await router.push(returnUrl)
      
      // Forçar reload da página para garantir que a interface seja atualizada
      setTimeout(() => {
        window.location.reload()
      }, 100)
    }, 1000)
    
  } catch (err: any) {
    console.error('❌ GoogleCallback: Erro no login:', err)
    error.value = err.message || 'Erro ao processar login com Google'
    loading.value = false
  }
}

onMounted(() => {
  console.log('🚀 GoogleCallback: Componente montado, iniciando processamento...')
  handleGoogleCallback()
})
</script>

<style scoped>
.google-callback {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #f5f5f5;
}

.box {
  max-width: 400px;
  margin: 0 auto;
}

/* Loading spinner */
.lds-ring {
  display: inline-block;
  position: relative;
  width: 80px;
  height: 80px;
}
.lds-ring div {
  box-sizing: border-box;
  display: block;
  position: absolute;
  width: 64px;
  height: 64px;
  margin: 8px;
  border: 8px solid #3273dc;
  border-radius: 50%;
  animation: lds-ring 1.2s cubic-bezier(0.5, 0, 0.5, 1) infinite;
  border-color: #3273dc transparent transparent transparent;
}
.lds-ring div:nth-child(1) { animation-delay: -0.45s; }
.lds-ring div:nth-child(2) { animation-delay: -0.3s; }
.lds-ring div:nth-child(3) { animation-delay: -0.15s; }

@keyframes lds-ring {
  0% {
    transform: rotate(0deg);
  }
  100% {
    transform: rotate(360deg);
  }
}
</style>
