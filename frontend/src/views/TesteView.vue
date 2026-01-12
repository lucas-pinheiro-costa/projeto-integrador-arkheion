<script setup lang="ts">
import { ref, computed, reactive, onMounted, onUnmounted } from 'vue'
import { useAuthStore } from '@/stores/auth.store'
import authService from '@/services/auth.service'

// Logos
import logomarca from '@/assets/logomarca.svg'
import logomarcaEscuro from '@/assets/logomarca_escuro.svg'

// Shadcn UI
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter } from '@/components/ui/card'
import { Alert, AlertTitle, AlertDescription } from '@/components/ui/alert'
import { Separator } from '@/components/ui/separator'

const authStore = useAuthStore()
const usuario = computed(() => authStore.user)

// Estados
const isEditing = ref(false)
const salvando = ref(false)
const erro = ref('')
const sucesso = ref('')
const isDark = ref(false)

// Formulário
const form = reactive({
  first_name: '',
  last_name: '',
  username: '',
  email: ''
})

// --- Configuração de Tema ---
let observer: MutationObserver | null = null
onMounted(() => {
  isDark.value = document.documentElement.classList.contains('dark')
  observer = new MutationObserver(() => {
    isDark.value = document.documentElement.classList.contains('dark')
  })
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] })

  resetForm()
})
onUnmounted(() => observer?.disconnect())

const currentLogo = computed(() => isDark.value ? logomarcaEscuro : logomarca)

// --- Lógica ---
function resetForm() {
  if (usuario.value) {
    form.first_name = usuario.value.first_name || ''
    form.last_name = usuario.value.last_name || ''
    form.username = usuario.value.username || ''
    form.email = usuario.value.email || ''
  }
}

function toggleEdit() {
  if (isEditing.value) {
    resetForm()
    erro.value = ''
    sucesso.value = ''
  }
  isEditing.value = !isEditing.value
}

async function salvarPerfil() {
  salvando.value = true
  erro.value = ''
  sucesso.value = ''

  try {
    await authService.updateProfile({
      first_name: form.first_name,
      last_name: form.last_name,
      email: form.email
    })
    await authStore.refreshUserData()

    sucesso.value = 'Perfil atualizado com sucesso!'
    isEditing.value = false

  } catch (err: any) {
    erro.value = err.message || 'Erro ao atualizar perfil.'
  } finally {
    salvando.value = false
  }
}
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background text-foreground">

    <div
      class="relative overflow-hidden py-10 text-center shadow-md transition-colors duration-300"
      :class="isDark ? 'bg-wine-red' : 'bg-off-white'"
    >
      <div class="absolute inset-0 opacity-10 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')]"></div>
      <div class="relative z-10 container mx-auto px-4 flex flex-col items-center">
        <img :src="currentLogo" alt="Arkheion" class="h-12 drop-shadow-md" />
        <h1
          class="mt-3 text-xl font-bold font-title tracking-wide"
          :class="isDark ? 'text-off-white' : 'text-wine-red'"
        >
          Minha Guilda Pessoal
        </h1>
      </div>
    </div>

    <section class="flex-1 py-8 px-4 sm:px-6">
      <div class="container mx-auto max-w-3xl">

        <Card class="border-t-4 border-t-wine-red shadow-lg overflow-hidden">

          <CardHeader class="pb-6 border-b border-border/50 bg-muted/20 px-6 sm:px-8">
            <div class="flex items-center gap-5">
              <div class="h-14 w-14 rounded-full bg-wine-red/10 flex-shrink-0 flex items-center justify-center text-wine-red dark:text-off-white text-2xl shadow-sm border border-wine-red/20 dark:border-off-white/20">
                <font-awesome-icon icon="fa-solid fa-user" />
              </div>
              <div class="space-y-1 text-left">
                <CardTitle class="text-2xl font-bold text-wine-red dark:text-off-white">Perfil do Usuário</CardTitle>
                <CardDescription class="text-base">Gerencie suas informações de acesso e identidade.</CardDescription>
              </div>
            </div>
          </CardHeader>

          <CardContent class="space-y-8 pt-8 px-6 sm:px-10">

            <div v-if="erro" class="animate-in fade-in slide-in-from-top-2">
              <Alert variant="destructive">
                <font-awesome-icon icon="fa-solid fa-circle-exclamation" class="h-4 w-4" />
                <AlertTitle class="ml-2">Erro</AlertTitle>
                <AlertDescription class="ml-2">{{ erro }}</AlertDescription>
              </Alert>
            </div>
            <div v-if="sucesso" class="animate-in fade-in slide-in-from-top-2">
              <Alert class="border-moss-green text-moss-green bg-moss-green/10">
                <font-awesome-icon icon="fa-solid fa-check-circle" class="h-4 w-4" />
                <AlertTitle class="ml-2">Sucesso</AlertTitle>
                <AlertDescription class="ml-2">{{ sucesso }}</AlertDescription>
              </Alert>
            </div>

            <form @submit.prevent="salvarPerfil">
              <div class="flex flex-col gap-7">

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">
                  <div class="space-y-2">
                    <Label for="first_name" class="font-semibold text-foreground/90">Nome</Label>
                    <Input id="first_name" v-model="form.first_name" :disabled="!isEditing" placeholder="Seu nome" class="bg-background h-11" />
                  </div>
                  <div class="space-y-2">
                    <Label for="last_name" class="font-semibold text-foreground/90">Sobrenome</Label>
                    <Input id="last_name" v-model="form.last_name" :disabled="!isEditing" placeholder="Seu sobrenome" class="bg-background h-11" />
                  </div>
                </div>

                <Separator class="opacity-50" />

                <div class="space-y-2">
                  <div class="flex items-center gap-2">
                    <font-awesome-icon icon="fa-solid fa-lock" class="text-wine-red dark:text-off-white h-4 w-4 transition-colors duration-200" />
                    <Label for="username" class="font-semibold text-foreground/90">Nome de Usuário</Label>
                  </div>

                  <Input id="username" v-model="form.username" disabled class="bg-muted h-11" />

                  <p v-if="isEditing" class="text-sm text-muted-foreground animate-in fade-in slide-in-from-top-1">
                    O nome de usuário é sua identidade única e não pode ser alterado.
                  </p>
                </div>

                <div class="space-y-2">
                  <div class="flex items-center gap-2">
                    <font-awesome-icon icon="fa-solid fa-envelope" class="text-wine-red dark:text-off-white h-4 w-4 transition-colors duration-200" />
                    <Label for="email" class="font-semibold text-foreground/90">Email</Label>
                  </div>

                  <Input id="email" v-model="form.email" :disabled="!isEditing" type="email" class="bg-background h-11" placeholder="seu@email.com" />
                </div>

                <div class="space-y-2">
                  <div class="flex items-center gap-2">
                     <font-awesome-icon icon="fa-solid fa-key" class="text-wine-red dark:text-off-white h-4 w-4 transition-colors duration-200" />
                     <Label class="font-semibold text-foreground/90">Senha</Label>
                  </div>

                  <Input value="********" disabled class="bg-muted tracking-widest font-bold h-11 text-lg" />

                  <p v-if="isEditing" class="text-sm text-muted-foreground animate-in fade-in slide-in-from-top-1">
                    Para alterar sua senha, use a opção "Esqueci minha senha" na tela de login.
                  </p>
                </div>

              </div>
            </form>
          </CardContent>

          <CardFooter class="flex flex-col-reverse sm:flex-row justify-end gap-4 bg-muted/30 border-t border-border py-5 px-6 sm:px-10">

            <Button
              v-if="!isEditing"
              @click="toggleEdit"
              size="lg"
              class="w-full sm:w-auto bg-wine-red hover:bg-wine-red/90 text-white gap-3 shadow-sm text-base"
            >
              <font-awesome-icon icon="fa-solid fa-pen-to-square" />
              Editar Informações
            </Button>

            <template v-else>
              <Button
                variant="ghost"
                size="lg"
                @click="toggleEdit"
                class="w-full sm:w-auto text-base"
                :disabled="salvando"
              >
                Cancelar
              </Button>
              <Button
                @click="salvarPerfil"
                size="lg"
                :disabled="salvando"
                class="w-full sm:w-auto bg-moss-green hover:bg-moss-green/90 text-white gap-3 shadow-sm text-base"
              >
                <font-awesome-icon v-if="salvando" icon="fa-solid fa-spinner" spin />
                <font-awesome-icon v-else icon="fa-solid fa-floppy-disk" />
                {{ salvando ? 'Salvando...' : 'Salvar Alterações' }}
              </Button>
            </template>

          </CardFooter>
        </Card>

      </div>
    </section>
  </div>
</template>
