<script setup lang="ts">
import { computed, onMounted, ref, provide } from 'vue'
import { RouterView } from 'vue-router'
import { useAuthStore } from './stores/auth.store'

// Componentes shared (Tailwind/shadcn)
import Header from './components/shared/Header.vue'
import Footer from './components/shared/Footer.vue'
import AuthModal from './components/AuthModal.vue'

const authStore = useAuthStore()

// Estado reativo baseado na store
const usuario = computed(() => authStore.user)
const isLoggedIn = computed(() => authStore.isLoggedIn)

// Controle do modal de autenticação (centralizado no App)
const authModalAberto = ref(false)

function abrirAuthModal() {
  authModalAberto.value = true
}

function fecharAuthModal() {
  authModalAberto.value = false
}

// Provide para componentes filhos poderem abrir o modal
provide('openAuthModal', abrirAuthModal)

onMounted(() => {
  console.log('🚀 App: Inicializando aplicação...')

  // A store já inicializa automaticamente com dados do localStorage
  try {
    authStore.initializeStore()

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
    <!-- Header novo (Tailwind/shadcn) -->
    <Header
      :isLoggedIn="isLoggedIn"
      @logout="onLogout"
      @userUpdated="onUserUpdated"
      @loginSuccess="onLoginSuccess"
      @openAuthModal="abrirAuthModal"
    />

    <!-- Conteúdo principal -->
    <main class="flex-1">
      <RouterView />
    </main>

    <!-- Footer novo (Tailwind/shadcn) -->
    <Footer />

    <!-- Modal de Autenticação (fora do Header para sobrepor corretamente) -->
    <AuthModal 
      :isOpen="authModalAberto" 
      @close="fecharAuthModal" 
      @loginSuccess="onLoginSuccess" 
    />
  </div>
</template>
