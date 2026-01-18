<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth.store'

// Shadcn UI Components
import { Card, CardHeader, CardTitle, CardContent, CardFooter } from '@/components/ui/card'
import { Alert, AlertTitle, AlertDescription } from '@/components/ui/alert'
import AppButton from '@/components/shared/AppButton.vue'

const router = useRouter()
const authStore = useAuthStore()
const loading = ref(true)
const error = ref('')
const statusMessage = ref('Estabelecendo conexão mística...')

const goHome = () => router.push('/')

const handleGoogleCallback = async () => {
  const urlParams = new URLSearchParams(window.location.search)
  const code = urlParams.get('code')
  const errorParam = urlParams.get('error')

  console.log('📥 GoogleCallback: Processando retorno...')

  if (errorParam) {
    error.value = 'A autorização foi cancelada ou falhou.'
    loading.value = false
    return
  }

  if (!code) {
    error.value = 'Código de autorização não encontrado na resposta.'
    loading.value = false
    return
  }

  try {
    statusMessage.value = 'Validando credenciais...'
    // A redirect_uri DEVE ser idêntica à enviada no login
    const redirect_uri = `${window.location.origin}/auth/google/callback`

    await authStore.loginWithGoogle({ code, redirect_uri })

    statusMessage.value = 'Sucesso! Abrindo o grimório...'

    // Pequeno delay para usuário ver a mensagem de sucesso
    setTimeout(async () => {
      await authStore.refreshUserData()
      const returnUrl = authStore.returnUrl || '/personagens'

      authStore.returnUrl = null
      await router.push(returnUrl)

      // Reload para garantir que todos os estados globais (menu, avatar) atualizem
      setTimeout(() => window.location.reload(), 100)
    }, 1000)

  } catch (err: any) {
    console.error('❌ Erro no login:', err)
    error.value = err.message || 'Falha ao autenticar com Google.'
    loading.value = false
  }
}

onMounted(() => {
  handleGoogleCallback()
})
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-background p-4 relative overflow-hidden">

    <div class="absolute inset-0 opacity-5 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')] pointer-events-none"></div>

    <Card class="w-full max-w-md shadow-lg border-t-4 border-t-wine-red dark:border-t-off-white animate-in fade-in zoom-in-95 duration-500 relative z-10">

      <CardHeader class="text-center pb-2">
        <CardTitle class="text-xl font-title text-wine-red dark:text-off-white">
          Arkheion
        </CardTitle>
      </CardHeader>

      <CardContent class="flex flex-col items-center justify-center py-8 space-y-6">

        <div v-if="loading" class="text-center space-y-4">
          <div class="relative flex justify-center">
            <div class="absolute inset-0 bg-wine-red/20 rounded-full blur-xl animate-pulse w-12 h-12 mx-auto"></div>
            <font-awesome-icon
              icon="fa-solid fa-spinner"
              spin
              class="text-4xl text-wine-red dark:text-off-white relative z-10"
            />
          </div>
          <p class="text-muted-foreground text-sm animate-pulse font-medium">
            {{ statusMessage }}
          </p>
        </div>

        <Alert v-else variant="destructive" class="border-destructive/50 bg-destructive/10">
          <font-awesome-icon icon="fa-solid fa-circle-exclamation" class="h-4 w-4" />
          <AlertTitle>Falha na Autenticação</AlertTitle>
          <AlertDescription class="mt-2 text-xs">
            {{ error }}
          </AlertDescription>
        </Alert>

      </CardContent>

      <CardFooter v-if="!loading" class="justify-center pt-0 pb-6">
        <AppButton @click="goHome" variant="secondary" size="sm">
          <template #icon-left>
            <font-awesome-icon icon="fa-solid fa-arrow-left" />
          </template>
          Voltar ao Início
        </AppButton>
      </CardFooter>

    </Card>
  </div>
</template>
