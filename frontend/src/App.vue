<script setup lang="ts">
import { computed, onMounted, ref, provide } from 'vue'
import { RouterView } from 'vue-router'
import { useAuthStore } from './stores/auth.store'

// Componentes shared (Tailwind/shadcn)
import Header from './components/shared/Header.vue'
import Footer from './components/shared/Footer.vue'
import AuthModal from './components/modais/AuthModal.vue' // Verifique se o caminho está correto

const authStore = useAuthStore()

// Estado reativo baseado na store
const usuario = computed(() => authStore.user)
const isLoggedIn = computed(() => authStore.isLoggedIn)

// Controle do modal de autenticação
const authModalAberto = ref(false)

function abrirAuthModal() {
  console.log('🔓 App: Abrindo modal...')
  authModalAberto.value = true
}

function fecharAuthModal() {
  console.log('🔒 App: Fechando modal...')
  authModalAberto.value = false
}

// Provide para componentes filhos
provide('openAuthModal', abrirAuthModal)

onMounted(async () => {
  console.log('🚀 App: Inicializando aplicação...')
  try {
    // Se sua store for async, pode ser bom aguardar, mas não é obrigatório se for síncrono
    await authStore.initializeStore()

    if (isLoggedIn.value) {
      console.log('✅ App: Usuário já logado:', usuario.value?.username)
    } else {
      console.log('ℹ️ App: Usuário não logado')
    }
  } catch (error) {
    console.error('❌ App: Erro ao inicializar store:', error)
  }
})

function onLoginSuccess() {
  console.log('✅ App: Login/registro realizado com sucesso!')
  fecharAuthModal()
  authStore.refreshUserData()
}

async function onLogout() {
  console.log('🚪 App: Fazendo logout...')
  await authStore.logout()
}

function onUserUpdated() {
  console.log('🔄 App: Dados do usuário atualizados')
  authStore.refreshUserData()
}
</script>

<template>
  <div class="flex flex-col min-h-screen">
    <Header
      :isLoggedIn="isLoggedIn"
      @logout="onLogout"
      @userUpdated="onUserUpdated"
      @loginSuccess="onLoginSuccess"
      @openAuthModal="abrirAuthModal"
    />

    <main class="flex-1">
      <RouterView />
    </main>

    <Footer />

    <AuthModal
      :isOpen="authModalAberto"
      @close="fecharAuthModal"
      @loginSuccess="onLoginSuccess"
    />
  </div>
</template>
