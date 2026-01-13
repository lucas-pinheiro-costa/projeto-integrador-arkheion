<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { useAuthStore } from '@/stores/auth.store'
import type { LoginCredentials, RegisterData } from '@/services/auth.service'

// Componentes UI
import Modal from '@/components/modais/Modal.vue'
import GoogleLogin from '@/components/modais/utils/GoogleLogin.vue'
import AppButton from '@/components/shared/AppButton.vue'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Alert, AlertDescription } from '@/components/ui/alert'

const props = defineProps<{
  isOpen: boolean
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'loginSuccess'): void
  (e: 'update:isOpen', value: boolean): void
}>()

const authStore = useAuthStore()

// --- ESTADOS ---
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

// --- VALIDAÇÕES (Mantidas iguais) ---
const validacoes = computed(() => {
  const errors: string[] = []

  if (!modoLogin.value) {
    if (formCadastro.username && !/^[a-zA-Z0-9_]{3,}$/.test(formCadastro.username)) {
      errors.push('Nome de usuário: min. 3 caracteres (apenas letras, números e _)')
    }

    if (formCadastro.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formCadastro.email)) {
      errors.push('Email inválido')
    }

    if (
      formCadastro.password &&
      !/^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*#?&]{8,}$/.test(formCadastro.password)
    ) {
      errors.push('Senha fraca: min. 8 caracteres, 1 letra e 1 número')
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

// --- AÇÕES (Mantidas iguais) ---
function handleUpdateOpen(val: boolean) {
  if (!val) fecharModal()
  emit('update:isOpen', val)
}

async function fazerLogin() {
  if (!podeSubmeterLogin.value) {
    erro.value = 'Por favor, preencha todos os campos corretamente.'
    return
  }

  processando.value = true
  erro.value = ''

  try {
    await authStore.login(formLogin)

    emit('loginSuccess')
    fecharModal()

    setTimeout(() => {
      window.location.reload()
    }, 500)
  } catch (error: any) {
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
    formCadastro.password_confirm = confirmarSenha.value
    await authStore.register(formCadastro)

    emit('loginSuccess')
    fecharModal()

    setTimeout(() => {
      window.location.reload()
    }, 500)
  } catch (error: any) {
    erro.value = error.message || 'Erro ao criar conta. Tente novamente.'
  } finally {
    processando.value = false
  }
}

function fecharModal() {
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

  emit('update:isOpen', false)
  emit('close')
}
</script>

<template>
  <Modal
    :open="isOpen"
    @update:open="handleUpdateOpen"
    :title="modoLogin ? 'Bem-vindo de volta' : 'Crie sua Guilda'"
    :description="modoLogin ? 'Entre para gerenciar suas fichas.' : 'Junte-se ao Arkheion gratuitamente.'"
    maxWidth="sm:max-w-[450px]"
  >
    <div class="grid grid-cols-2 gap-1 p-1 bg-muted/50 rounded-lg mb-6">
      <button
        type="button"
        @click="modoLogin = true"
        class="text-sm font-medium py-2 rounded-md transition-all duration-200 flex items-center justify-center gap-2"
        :class="modoLogin ? 'bg-background text-foreground shadow-sm' : 'text-muted-foreground hover:text-foreground'"
      >
        <font-awesome-icon icon="fa-solid fa-right-to-bracket" />
        Entrar
      </button>
      <button
        type="button"
        @click="modoLogin = false"
        class="text-sm font-medium py-2 rounded-md transition-all duration-200 flex items-center justify-center gap-2"
        :class="!modoLogin ? 'bg-background text-foreground shadow-sm' : 'text-muted-foreground hover:text-foreground'"
      >
        <font-awesome-icon icon="fa-solid fa-user-plus" />
        Criar Conta
      </button>
    </div>

    <form v-if="modoLogin" @submit.prevent="fazerLogin" class="space-y-4 animate-in fade-in slide-in-from-left-4 duration-300">

      <div class="space-y-2">
        <div class="flex items-center gap-2">
          <font-awesome-icon icon="fa-solid fa-user" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
          <Label for="login-username">Nome de usuário</Label>
        </div>
        <Input
          id="login-username"
          v-model="formLogin.username"
          placeholder="Seu usuário"
          :class="{'border-destructive': formLogin.username && formLogin.username.length < 3}"
          required
        />
        <p v-if="formLogin.username && formLogin.username.length < 3" class="text-[0.8rem] text-destructive">
          Mínimo de 3 caracteres.
        </p>
      </div>

      <div class="space-y-2">
        <div class="flex items-center justify-between">
            <div class="flex items-center gap-2">
              <font-awesome-icon icon="fa-solid fa-key" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
              <Label for="login-password">Senha</Label>
            </div>
            <a href="#" class="text-xs text-muted-foreground hover:text-primary underline-offset-4 hover:underline">
                Esqueceu a senha?
            </a>
        </div>
        <Input
          id="login-password"
          type="password"
          v-model="formLogin.password"
          placeholder="••••••"
          :class="{'border-destructive': formLogin.password && formLogin.password.length < 6}"
          required
        />
      </div>

      <div v-if="erro" class="text-sm text-destructive bg-destructive/10 p-3 rounded-md flex items-center gap-2">
        <font-awesome-icon icon="fa-solid fa-circle-exclamation" />
        {{ erro }}
      </div>

      <AppButton
        type="submit"
        variant="secondary"
        :fullWidth="true"
        :loading="processando"
        :disabled="!podeSubmeterLogin"
      >
        <template #icon-left>
          <font-awesome-icon icon="fa-solid fa-right-to-bracket" />
        </template>
        {{ processando ? 'Entrando...' : 'Entrar' }}
      </AppButton>

    </form>

    <form v-else @submit.prevent="fazerCadastro" class="space-y-4 animate-in fade-in slide-in-from-right-4 duration-300">

      <div class="space-y-2">
        <div class="flex items-center gap-2">
          <font-awesome-icon icon="fa-solid fa-user" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
          <Label for="reg-username">Nome de usuário *</Label>
        </div>
        <Input
          id="reg-username"
          v-model="formCadastro.username"
          placeholder="Ex: mestre_rpg"
          required
          :class="{'border-destructive': formCadastro.username && !/^[a-zA-Z0-9_]{3,}$/.test(formCadastro.username)}"
        />
        <p v-if="formCadastro.username && !/^[a-zA-Z0-9_]{3,}$/.test(formCadastro.username)" class="text-[0.8rem] text-destructive">
             Apenas letras, números e underline (min 3).
        </p>
      </div>

      <div class="space-y-2">
        <div class="flex items-center gap-2">
          <font-awesome-icon icon="fa-solid fa-envelope" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
          <Label for="reg-email">Email *</Label>
        </div>
        <Input
          id="reg-email"
          type="email"
          v-model="formCadastro.email"
          placeholder="seu@email.com"
          required
        />
      </div>

      <div class="grid grid-cols-2 gap-4">
        <div class="space-y-2">
          <div class="flex items-center gap-2">
            <font-awesome-icon icon="fa-solid fa-id-card" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
            <Label for="first_name">Nome</Label>
          </div>
          <Input id="first_name" v-model="formCadastro.first_name" placeholder="João" />
        </div>
        <div class="space-y-2">
          <div class="flex items-center gap-2">
             <font-awesome-icon icon="fa-solid fa-id-card" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
             <Label for="last_name">Sobrenome</Label>
          </div>
          <Input id="last_name" v-model="formCadastro.last_name" placeholder="Silva" />
        </div>
      </div>

      <div class="space-y-2">
        <div class="flex items-center gap-2">
          <font-awesome-icon icon="fa-solid fa-key" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
          <Label for="reg-password">Senha *</Label>
        </div>
        <Input
          id="reg-password"
          type="password"
          v-model="formCadastro.password"
          placeholder="Mínimo 8 caracteres"
          required
        />
      </div>

      <div class="space-y-2">
        <div class="flex items-center gap-2">
          <font-awesome-icon icon="fa-solid fa-lock" class="text-wine-red dark:text-off-white h-3.5 w-3.5 transition-colors" />
          <Label for="confirm-password">Confirmar Senha *</Label>
        </div>
        <Input
          id="confirm-password"
          type="password"
          v-model="confirmarSenha"
          placeholder="Repita a senha"
          required
          :class="{'border-destructive': confirmarSenha && formCadastro.password !== confirmarSenha}"
        />
        <p v-if="confirmarSenha && formCadastro.password !== confirmarSenha" class="text-[0.8rem] text-destructive">
             As senhas não coincidem.
        </p>
      </div>

      <Alert v-if="validacoes.length > 0 && (formCadastro.password || formCadastro.username)" variant="destructive" class="py-2">
        <AlertDescription>
          <ul class="list-disc list-inside text-xs">
            <li v-for="err in validacoes" :key="err">{{ err }}</li>
          </ul>
        </AlertDescription>
      </Alert>

      <div v-if="erro" class="text-sm text-destructive bg-destructive/10 p-3 rounded-md flex items-center gap-2">
        <font-awesome-icon icon="fa-solid fa-circle-exclamation" />
        {{ erro }}
      </div>

      <AppButton
        type="submit"
        variant="secondary"
        :fullWidth="true"
        :loading="processando"
        :disabled="!podeSubmeterCadastro"
      >
        <template #icon-left>
           <font-awesome-icon icon="fa-solid fa-user-plus" />
        </template>
        {{ processando ? 'Criando conta...' : 'Criar Conta' }}
      </AppButton>

    </form>

    <div class="mt-6">
      <div class="relative">
        <div class="absolute inset-0 flex items-center">
          <span class="w-full border-t border-border"></span>
        </div>
        <div class="relative flex justify-center text-xs uppercase">
          <span class="bg-background px-2 text-muted-foreground">Ou continue com</span>
        </div>
      </div>

      <div class="mt-4">
        <GoogleLogin class="w-full" />
      </div>
    </div>

  </Modal>
</template>
