<template>
  <!-- Se usuário logado, mostrar dropdown -->
  <div
    v-if="authStore.isLoggedIn"
    class="dropdown"
    :class="{ 'is-active': menuAberto }"
    ref="dropdown"
  >
    <div class="dropdown-trigger">
      <button
        class="button is-light"
        aria-haspopup="true"
        aria-controls="dropdown-menu"
        @click="toggleMenu"
      >
        <span>{{ nomeUsuario }}</span>
        <span class="icon is-small">
          <span>▼</span>
        </span>
      </button>
    </div>
    <div class="dropdown-menu" id="dropdown-menu" role="menu">
      <div class="dropdown-content">
        <a @click="abrirPerfilModal" class="dropdown-item">
          <span>👤 Editar Perfil</span>
        </a>
        <hr class="dropdown-divider" />
        <a @click="fazerLogout" class="dropdown-item">
          <span>🚪 Sair</span>
        </a>
      </div>
    </div>
  </div>

  <!-- Se usuário não logado, mostrar botão de login -->
  <div v-else>
    <button class="button is-dark" @click="abrirAuthModal">
      <span>Entrar</span>
    </button>
  </div>

  <!-- Modal de Edição de Perfil -->
  <Modal :isOpen="perfilModalAberto" title="Editar Perfil" size="medium" @close="fecharPerfilModal">
    <form @submit.prevent="salvarPerfil">
      <div class="columns">
        <div class="column is-half">
          <div class="field">
            <label class="label">Nome <span class="has-text-grey">(opcional)</span></label>
            <div class="control">
              <input
                v-model="formPerfil.first_name"
                class="input"
                type="text"
                placeholder="Seu nome"
              />
            </div>
          </div>
        </div>
        <div class="column is-half">
          <div class="field">
            <label class="label">Sobrenome <span class="has-text-grey">(opcional)</span></label>
            <div class="control">
              <input
                v-model="formPerfil.last_name"
                class="input"
                type="text"
                placeholder="Seu sobrenome"
              />
            </div>
          </div>
        </div>
      </div>

      <div class="field">
        <label class="label">Nome de usuário</label>
        <div class="control">
          <input
            :value="formPerfil.username"
            class="input"
            type="text"
            disabled
            title="O nome de usuário não pode ser alterado"
          />
        </div>
        <p class="help">O nome de usuário não pode ser alterado</p>
      </div>

      <div class="field">
        <label class="label">Email <span class="has-text-grey">(opcional)</span></label>
        <div class="control">
          <input
            v-model="formPerfil.email"
            class="input"
            type="email"
            placeholder="seu@email.com"
          />
        </div>
      </div>
      <div v-if="erro" class="notification is-danger is-light">
        {{ erro }}
      </div>

      <div v-if="sucesso" class="notification is-success is-light">
        {{ sucesso }}
      </div>
    </form>

    <template #footer>
      <div class="level is-fullwidth">
        <div class="level-left">
          <button @click="fecharPerfilModal" class="button" :disabled="salvando">Cancelar</button>
        </div>
        <div class="level-right">
          <button @click="salvarPerfil" class="button is-dark" :disabled="salvando">
            {{ salvando ? 'Salvando...' : 'Salvar' }}
          </button>
        </div>
      </div>
    </template>
  </Modal>

  <!-- Modal de Autenticação -->
  <AuthModal :isOpen="authModalAberto" @close="fecharAuthModal" @loginSuccess="onLoginSuccess" />
</template>

<script setup lang="ts">
import { ref, computed, reactive, onMounted, onUnmounted } from 'vue'
import Modal from './shared/Modal.vue'
import AuthModal from './AuthModal.vue'
import { useAuthStore } from '@/stores/auth.store'
import authService from '@/services/auth.service'
import type { User } from '@/services/auth.service'

const props = defineProps<{
  user?: User
}>()

const emit = defineEmits<{
  logout: []
  userUpdated: []
  loginSuccess: []
}>()

const authStore = useAuthStore()
const menuAberto = ref(false)
const perfilModalAberto = ref(false)
const authModalAberto = ref(false)
const salvando = ref(false)
const erro = ref('')
const sucesso = ref('')
const dropdown = ref<HTMLElement>()

const formPerfil = reactive<Partial<User>>({
  id: 0,
  username: '',
  email: '',
  first_name: '',
  last_name: '',
})

const nomeUsuario = computed(() => {
  if (authStore.user?.first_name || authStore.user?.last_name) {
    return `${authStore.user.first_name} ${authStore.user.last_name}`.trim()
  }
  return authStore.user?.username || 'Usuário'
})

function toggleMenu() {
  menuAberto.value = !menuAberto.value
}

function fecharMenu() {
  menuAberto.value = false
}

function abrirPerfilModal() {
  if (!authStore.user) return

  // Pré-preencher formulário com dados atuais
  Object.assign(formPerfil, {
    id: authStore.user.id,
    username: authStore.user.username,
    email: authStore.user.email,
    first_name: authStore.user.first_name,
    last_name: authStore.user.last_name,
  })

  perfilModalAberto.value = true
  fecharMenu()
}

function fecharPerfilModal() {
  perfilModalAberto.value = false
  erro.value = ''
  sucesso.value = ''
  salvando.value = false
}

// Funções do AuthModal
function abrirAuthModal() {
  authModalAberto.value = true
}

function fecharAuthModal() {
  authModalAberto.value = false
}

function onLoginSuccess() {
  // Após login bem-sucedido, fechar modal e emitir evento
  fecharAuthModal()
  emit('loginSuccess')
}

async function salvarPerfil() {
  salvando.value = true
  erro.value = ''
  sucesso.value = ''

  try {
    // Usar o serviço para atualizar perfil
    const usuarioAtualizado = await authService.updateProfile({
      email: formPerfil.email,
      first_name: formPerfil.first_name,
    })

    // Atualizar dados na store
    await authStore.refreshUserData()

    sucesso.value = 'Perfil atualizado com sucesso!'
    emit('userUpdated')

    // Fechar modal após 2 segundos
    setTimeout(() => {
      fecharPerfilModal()
    }, 2000)
  } catch (error: any) {
    console.error('Erro ao atualizar perfil:', error)
    erro.value = error.message || 'Erro ao atualizar perfil. Tente novamente.'
  } finally {
    salvando.value = false
  }
}

async function fazerLogout() {
  try {
    await authStore.logout()
    emit('logout')
  } catch (error) {
    console.error('Erro no logout:', error)
    // Mesmo com erro, fazer logout local
    emit('logout')
  }
  fecharMenu()
}

// Fechar menu quando clicar fora
function handleClickOutside(event: Event) {
  if (dropdown.value && !dropdown.value.contains(event.target as Node)) {
    fecharMenu()
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})

// Expor método para componentes pai
defineExpose({
  abrirAuthModal
})
</script>

<style scoped>
.dropdown-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.dropdown-item:hover {
  background-color: #f5f5f5;
}
</style>
