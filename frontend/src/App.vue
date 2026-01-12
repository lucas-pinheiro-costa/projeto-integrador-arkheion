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
  authModalAberto.value = true
}


function fecharAuthModal() {
  authModalAberto.value = false
}

// Provide para componentes filhos
provide('openAuthModal', abrirAuthModal)

onMounted(async () => {
  try {
    await authStore.initializeStore()
  } catch (error) {
    // erro ao inicializar store
  }
})


function onLoginSuccess() {
  fecharAuthModal()
  authStore.refreshUserData()
}


async function onLogout() {
  await authStore.logout()
}


function onUserUpdated() {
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
