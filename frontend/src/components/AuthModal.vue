<template>
  <!-- ESTE COMPONENTE É ANTIGO, APAGAR DEPOIS -->
  <Modal
    :isOpen="isOpen"
    :title="modoLogin ? 'Entrar' : 'Criar Conta'"
    size="medium"
    @close="fecharModal"
  >
    <div class="tabs is-centered">
      <ul>
        <li :class="{ 'is-active': modoLogin }">
          <a @click="modoLogin = true">Entrar</a>
        </li>
        <li :class="{ 'is-active': !modoLogin }">
          <a @click="modoLogin = false">Criar Conta</a>
        </li>
      </ul>
    </div>

    <!-- Formulário de Login -->
    <form v-if="modoLogin" @submit.prevent="fazerLogin">
      <div class="field">
        <label class="label">Nome de usuário</label>
        <div class="control">
          <input
            v-model="formLogin.username"
            class="input"
            :class="{ 'is-danger': formLogin.username && formLogin.username.length < 3 }"
            type="text"
            required
            placeholder="Digite seu nome de usuário"
          />
        </div>
        <p v-if="formLogin.username && formLogin.username.length < 3" class="help is-danger">
          Nome de usuário deve ter pelo menos 3 caracteres
        </p>
      </div>

      <div class="field">
        <label class="label">Senha</label>
        <div class="control">
          <input
            v-model="formLogin.password"
            class="input"
            :class="{ 'is-danger': formLogin.password && formLogin.password.length < 6 }"
            type="password"
            required
            placeholder="Digite sua senha"
          />
        </div>
        <p v-if="formLogin.password && formLogin.password.length < 6" class="help is-danger">
          Senha deve ter pelo menos 6 caracteres
        </p>
      </div>

      <div v-if="erro" class="notification is-danger is-light">
        {{ erro }}
      </div>

      <div class="field">
        <div class="control">
          <button
            type="submit"
            class="button is-dark is-fullwidth"
            :disabled="processando || !podeSubmeterLogin"
          >
            {{ processando ? 'Entrando...' : 'Entrar' }}
          </button>
        </div>
      </div>

      <!-- Divider -->
      <div class="has-text-centered my-4">
        <span class="tag is-light">ou</span>
      </div>

      <!-- Botão Google -->
      <div class="field">
        <div class="control">
          <GoogleLogin />
        </div>
      </div>
    </form>

    <!-- Formulário de Cadastro -->
    <form v-else @submit.prevent="fazerCadastro">
      <div class="field">
        <label class="label">Nome de usuário</label>
        <div class="control">
          <input
            v-model="formCadastro.username"
            class="input"
            :class="{
              'is-danger':
                formCadastro.username && !/^[a-zA-Z0-9_]{3,}$/.test(formCadastro.username),
            }"
            type="text"
            required
            placeholder="Escolha um nome de usuário (min. 3 caracteres)"
          />
        </div>
        <p
          v-if="formCadastro.username && !/^[a-zA-Z0-9_]{3,}$/.test(formCadastro.username)"
          class="help is-danger"
        >
          Nome de usuário deve ter pelo menos 3 caracteres (apenas letras, números e _)
        </p>
      </div>

      <!-- Campo Email obrigatório -->
      <div class="field">
        <label class="label">Email</label>
        <div class="control">
          <input
            v-model="formCadastro.email"
            class="input"
            :class="{
              'is-danger':
                formCadastro.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formCadastro.email),
            }"
            type="email"
            required
            placeholder="seu@email.com"
          />
        </div>
        <p
          v-if="formCadastro.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formCadastro.email)"
          class="help is-danger"
        >
          Email deve ter um formato válido
        </p>
      </div>

      <!-- Campos opcionais -->
      <div class="columns">
        <div class="column is-half">
          <div class="field">
            <label class="label">Nome <span class="has-text-grey">(opcional)</span></label>
            <div class="control">
              <input
                v-model="formCadastro.first_name"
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
                v-model="formCadastro.last_name"
                class="input"
                type="text"
                placeholder="Seu sobrenome"
              />
            </div>
          </div>
        </div>
      </div>

      <!-- Senha com validação forte -->
      <div class="field">
        <label class="label">Senha</label>
        <div class="control">
          <input
            v-model="formCadastro.password"
            class="input"
            :class="{
              'is-danger':
                formCadastro.password &&
                !/^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*#?&]{8,}$/.test(formCadastro.password),
            }"
            type="password"
            required
            placeholder="Mínimo 8 caracteres, com letras e números"
          />
        </div>
        <p
          v-if="
            formCadastro.password &&
            !/^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*#?&]{8,}$/.test(formCadastro.password)
          "
          class="help is-danger"
        >
          Senha deve ter pelo menos 8 caracteres, incluindo pelo menos 1 letra e 1 número
        </p>
      </div>

      <div class="field">
        <label class="label">Confirmar Senha</label>
        <div class="control">
          <input
            v-model="confirmarSenha"
            class="input"
            :class="{ 'is-danger': confirmarSenha && formCadastro.password !== confirmarSenha }"
            type="password"
            required
            placeholder="Digite a senha novamente"
          />
        </div>
        <p v-if="confirmarSenha && formCadastro.password !== confirmarSenha" class="help is-danger">
          As senhas não coincidem
        </p>
      </div>

      <!-- Mostrar validações gerais -->
      <div v-if="validacoes.length > 0" class="notification is-warning is-light">
        <ul>
          <li v-for="erro in validacoes" :key="erro">{{ erro }}</li>
        </ul>
      </div>

      <div v-if="erro" class="notification is-danger is-light">
        {{ erro }}
      </div>

      <div class="field">
        <div class="control">
          <button
            type="submit"
            class="button is-dark is-fullwidth"
            :disabled="processando || !podeSubmeterCadastro"
          >
            {{ processando ? 'Criando conta...' : 'Criar Conta' }}
          </button>
        </div>
      </div>

      <!-- Divider -->
      <div class="has-text-centered my-4">
        <span class="tag is-light">ou</span>
      </div>

      <!-- Botão Google -->
      <div class="field">
        <div class="control">
          <GoogleLogin />
        </div>
      </div>
    </form>
  </Modal>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import Modal from './shared/Modal.vue'
import GoogleLogin from './GoogleLogin.vue'
import { useAuthStore } from '@/stores/auth.store'
import type { LoginCredentials, RegisterData } from '@/services/auth.service'

defineProps<{
  isOpen: boolean
}>()

const emit = defineEmits<{
  close: []
  loginSuccess: []
}>()

const authStore = useAuthStore()

const modoLogin = ref(true)
const processando = ref(false)
const erro = ref('')
const confirmarSenha = ref('')

const formLogin = reactive<LoginCredentials>({
  username: '',
  password: '',
})

const formCadastro = reactive<RegisterData>({
  username: '',
  password: '',
  password_confirm: '',
  email: '',
  first_name: '',
  last_name: '',
})

// Validações melhoradas
const validacoes = computed(() => {
  const errors: string[] = []

  if (!modoLogin.value) {
    // Validações de registro
    if (formCadastro.username && !/^[a-zA-Z0-9_]{3,}$/.test(formCadastro.username)) {
      errors.push('Nome de usuário deve ter pelo menos 3 caracteres (apenas letras, números e _)')
    }

    if (formCadastro.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formCadastro.email)) {
      errors.push('Email deve ter um formato válido')
    }

    if (
      formCadastro.password &&
      !/^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*#?&]{8,}$/.test(formCadastro.password)
    ) {
      errors.push('Senha deve ter pelo menos 8 caracteres, incluindo pelo menos 1 letra e 1 número')
    }

    if (formCadastro.password !== confirmarSenha.value) {
      errors.push('As senhas não coincidem')
    }
  }

  return errors
})

const podeSubmeterLogin = computed(() => {
  return formLogin.username.length >= 3 && formLogin.password.length >= 6
})

const podeSubmeterCadastro = computed(() => {
  return (
    formCadastro.username.length >= 3 &&
    formCadastro.password.length >= 8 &&
    formCadastro.email.length > 0 &&
    confirmarSenha.value.length > 0 &&
    validacoes.value.length === 0
  )
})

async function fazerLogin() {
  if (!podeSubmeterLogin.value) {
    erro.value = 'Por favor, preencha todos os campos corretamente.'
    return
  }

  processando.value = true
  erro.value = ''

  try {
    console.log('🔐 Modal: Iniciando login...', { username: formLogin.username })
    await authStore.login(formLogin)

    console.log('✅ Modal: Login realizado com sucesso!')
    emit('loginSuccess')
    fecharModal()

    // Recarregar página após login bem-sucedido
    setTimeout(() => {
      window.location.reload()
    }, 500)
  } catch (error: any) {
    console.error('❌ Modal: Erro no login:', error)
    erro.value = error.message || 'Erro ao fazer login. Verifique suas credenciais.'
  } finally {
    processando.value = false
  }
}

async function fazerCadastro() {
  if (!podeSubmeterCadastro.value) {
    erro.value = validacoes.value.join('. ') || 'Por favor, preencha todos os campos obrigatórios.'
    return
  }

  processando.value = true
  erro.value = ''

  try {
    console.log('📝 Modal: Iniciando registro...', { username: formCadastro.username })

    // Adicionar password_confirm ao objeto
    formCadastro.password_confirm = confirmarSenha.value

    await authStore.register(formCadastro)

    console.log('✅ Modal: Registro realizado com sucesso!')
    emit('loginSuccess')
    fecharModal()

    // Recarregar página após registro bem-sucedido
    setTimeout(() => {
      window.location.reload()
    }, 500)
  } catch (error: any) {
    console.error('❌ Modal: Erro no registro:', error)
    erro.value = error.message || 'Erro ao criar conta. Tente novamente.'
  } finally {
    processando.value = false
  }
}

function fecharModal() {
  // Resetar formulários
  Object.assign(formLogin, { username: '', password: '' })
  Object.assign(formCadastro, {
    username: '',
    password: '',
    password_confirm: '',
    email: '',
    first_name: '',
    last_name: '',
  })
  confirmarSenha.value = ''
  erro.value = ''
  modoLogin.value = true
  processando.value = false

  emit('close')
}
</script>

<style scoped>
.tabs {
  margin-bottom: 1.5rem;
}

.tabs ul {
  border-bottom: 1px solid #dbdbdb;
}

.tabs li.is-active a {
  border-bottom-color: #363636;
  color: #363636;
}

.field {
  margin-bottom: 1rem;
}

.help.is-danger {
  font-size: 0.75rem;
  margin-top: 0.25rem;
}

.notification ul {
  margin: 0;
  padding-left: 1rem;
}

.notification li {
  list-style-type: disc;
}

.button[disabled] {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>
