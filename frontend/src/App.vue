<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { RouterLink, RouterView } from 'vue-router'
import UserMenu from './components/UserMenu.vue'
import { useAuthStore } from './stores/auth.store'

const authStore = useAuthStore()

// Estado reativo baseado na store
const usuario = computed(() => authStore.user)
const isLoggedIn = computed(() => authStore.isLoggedIn)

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
  // Atualizar dados do usuário se necessário
  authStore.refreshUserData()
}

async function onLogout() {
  console.log('🚪 App: Fazendo logout...')
  await authStore.logout()
}

function onUserUpdated() {
  console.log('🔄 App: Dados do usuário atualizados')
  // Atualizar dados na store
  authStore.refreshUserData()
}
</script>

<template>
  <!-- Navbar fixa no topo -->
  <nav class="navbar is-light is-fixed-top" role="navigation" aria-label="main navigation">
    <div class="container">
      <div class="navbar-brand">
        <RouterLink to="/" class="navbar-item">
          <strong>Arkheion</strong>
        </RouterLink>
      </div>

      <div class="navbar-menu">
        <div class="navbar-start">
          <RouterLink to="/" class="navbar-item">Home</RouterLink>
          <RouterLink to="/homebrew" class="navbar-item">Homebrew</RouterLink>
          <RouterLink v-if="isLoggedIn" to="/personagens" class="navbar-item">
            Personagens
          </RouterLink>
        </div>

        <div class="navbar-end">
          <div class="navbar-item">
            <UserMenu
              @logout="onLogout"
              @userUpdated="onUserUpdated"
              @loginSuccess="onLoginSuccess"
            />
          </div>
        </div>
      </div>
    </div>
  </nav>

  <main class="main-content">
    <RouterView />
  </main>
</template>

<style scoped>
.main-content {
  margin-top: 3.25rem; /* Altura da navbar fixa */
  min-height: calc(100vh - 3.25rem);
}
</style>
