<script setup lang="ts">
import { computed, ref, onMounted, onUnmounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth.store'
import type { Ficha } from '@/models/ficha.model'

// Logos
import logomarca from '@/assets/logomarca.svg'
import logomarcaEscuro from '@/assets/logomarca_escuro.svg'

// Componentes do Projeto
import CriarFichaModal from '@/components/CriarFichaModal.vue'
import AuthModal from '@/components/AuthModal.vue'

// Componentes Shadcn UI
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Alert, AlertTitle, AlertDescription } from '@/components/ui/alert'
import { Badge } from '@/components/ui/badge'

const authStore = useAuthStore()
const isLoggedIn = computed(() => authStore.isLoggedIn)
const usuario = computed(() => authStore.user)

// Controle de Modais
const modalCriacaoAberto = ref(false)
const authModalAberto = ref(false)
const isDark = ref(false)

// Observar mudanças de tema
let observer: MutationObserver | null = null

onMounted(() => {
  isDark.value = document.documentElement.classList.contains('dark')
  observer = new MutationObserver(() => {
    isDark.value = document.documentElement.classList.contains('dark')
  })
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] })
})

onUnmounted(() => observer?.disconnect())

const currentLogo = computed(() => isDark.value ? logomarcaEscuro : logomarca)

function abrirModalLogin() { authModalAberto.value = true }
function fecharAuthModal() { authModalAberto.value = false }
function abrirModalCriacao() { modalCriacaoAberto.value = true }
function fecharModalCriacao() { modalCriacaoAberto.value = false }

function fichasCriada(novaFicha: Ficha) {
  console.log('Nova ficha criada:', novaFicha)
  fecharModalCriacao()
}

function onLoginSuccess() {
  console.log('✅ HomeView: Login/registro realizado com sucesso!')
  fecharAuthModal()
  authStore.refreshUserData()
}
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background text-foreground">

    <div
      class="relative overflow-hidden py-24 text-center shadow-lg"
      :class="isDark ? 'bg-wine-red' : 'bg-off-white'"
    >
      <div class="absolute inset-0 opacity-10 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')]"></div>

      <div class="relative z-10 container mx-auto px-4">
        <img
          :src="currentLogo"
          alt="Arkheion"
          class="h-20 sm:h-28 mx-auto drop-shadow-md"
        />
        <p class="mt-6 text-xl font-bold sm:text-2xl max-w-2xl mx-auto"
           :class="isDark ? 'text-off-white' : 'text-wine-red'">
          Nunca foi tão fácil jogar Tormenta20!
        </p>
      </div>
    </div>

    <section class="py-20 bg-muted/50 border-y border-border">
      <div class="container mx-auto px-4 text-center">

        <div v-if="!isLoggedIn" class="space-y-8 animate-in slide-in-from-bottom-4 duration-700">
          <h2 class="text-3xl font-bold tracking-tight sm:text-4xl text-foreground">
            Comece sua Jornada em Arton!
          </h2>
          <p class="text-lg text-muted-foreground max-w-xl mx-auto">
            Crie sua conta gratuitamente e monte sua ficha em minutos.
          </p>

          <Button
            size="lg"
            @click="abrirModalLogin"
            class="h-14 px-8 text-lg shadow-lg transition-transform hover:scale-105 gap-2"
          >
            <font-awesome-icon icon="fa-solid fa-right-to-bracket" />
            Entrar / Criar Conta
          </Button>

          <div class="flex justify-center gap-6 text-sm font-medium text-muted-foreground mt-4">
            <span class="flex items-center gap-1">
              <font-awesome-icon icon="fa-solid fa-check" class="text-bright-red"/> 100% Gratuito
            </span>
            <span class="flex items-center gap-1">
              <font-awesome-icon icon="fa-solid fa-shield-halved" class="text-bright-red"/> Dados Seguros
            </span>
          </div>
        </div>

        <div v-else class="space-y-8 animate-in slide-in-from-bottom-4 duration-700">
          <h2 class="text-3xl font-bold tracking-tight sm:text-4xl text-wine-red dark:text-off-white">
            Bem-vindo de volta, {{ usuario?.username || 'Aventureiro' }}!
          </h2>
          <p class="text-lg text-muted-foreground">
            Sua lenda continua. O que vamos fazer hoje?
          </p>

          <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
            <RouterLink to="/personagens">
              <Button
                size="lg"
                class="w-full sm:w-auto h-14 px-8 text-lg rounded-full bg-bright-red hover:bg-bright-red/90 text-white shadow-md hover:scale-105 transition-transform gap-2"
              >
                <font-awesome-icon icon="fa-solid fa-scroll" />
                Ver Minhas Fichas
              </Button>
            </RouterLink>

            <Button
              variant="outline"
              size="lg"
              @click="abrirModalCriacao"
              class="w-full sm:w-auto h-14 px-8 text-lg rounded-full border-wine-red dark:border-off-white text-wine-red dark:text-off-white hover:bg-wine-red hover:text-white shadow-md hover:scale-105 transition-transform gap-2"
            >
              <font-awesome-icon icon="fa-solid fa-plus" />
              Criar Nova Ficha
            </Button>
          </div>
        </div>

      </div>
    </section>

    <section class="py-16">
      <div class="container mx-auto px-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-12 items-center">

          <div class="space-y-6">
            <div class="space-y-2">
              <h2 class="text-3xl font-bold tracking-tight text-foreground">O que é Tormenta 20?</h2>
              <div class="h-1 w-20 bg-bright-red rounded-full"></div>
            </div>

            <p class="text-lg text-muted-foreground leading-relaxed">
              <strong>Tormenta 20</strong> é o maior RPG do Brasil, criado pela
              <span class="font-semibold text-foreground">Jambô Editora</span>. O sistema utiliza dados de 20 lados (d20) e oferece uma experiência completa em <strong>Arton</strong>, um mundo de problemas, heróis e deuses.
            </p>

            <Alert class="bg-primary/5 border-primary/20 text-primary">
              <font-awesome-icon icon="fa-solid fa-dragon" class="h-4 w-4" />
              <AlertTitle class="font-bold ml-2">Ideal para:</AlertTitle>
              <AlertDescription class="ml-2">
                Iniciantes e veteranos que buscam aventuras épicas em um universo brasileiro rico em detalhes!
              </AlertDescription>
            </Alert>
          </div>

          <Card class="bg-muted/30 border-none shadow-sm">
            <CardHeader class="text-center pb-2">
              <CardTitle class="text-xl">Destaques do Sistema</CardTitle>
            </CardHeader>
            <CardContent class="grid grid-cols-2 gap-6 pt-6">

              <div class="flex flex-col items-center text-center space-y-2">
                <div class="p-3 bg-card rounded-full shadow-sm border border-border text-bright-red dark:text-off-white">
                  <font-awesome-icon icon="fa-solid fa-users" class="h-6 w-6" />
                </div>
                <div>
                  <p class="font-bold text-foreground">Raças & Classes</p>
                  <Badge variant="outline" class="text-[10px]">Balanceado</Badge>
                </div>
              </div>

              <div class="flex flex-col items-center text-center space-y-2">
                <div class="p-3 bg-card rounded-full shadow-sm border border-border text-bright-red dark:text-off-white">
                  <font-awesome-icon icon="fa-solid fa-wand-magic-sparkles" class="h-6 w-6" />
                </div>
                <div>
                  <p class="font-bold text-foreground">Poderes</p>
                  <Badge variant="outline" class="text-[10px]">Customizável</Badge>
                </div>
              </div>

              <div class="flex flex-col items-center text-center space-y-2">
                <div class="p-3 bg-card rounded-full shadow-sm border border-border text-bright-red dark:text-off-white">
                  <font-awesome-icon icon="fa-solid fa-dice-d20" class="h-6 w-6" />
                </div>
                <div>
                  <p class="font-bold text-foreground">Sistema d20</p>
                  <Badge variant="outline" class="text-[10px]">Clássico</Badge>
                </div>
              </div>

              <div class="flex flex-col items-center text-center space-y-2">
                <div class="p-3 bg-card rounded-full shadow-sm border border-border text-bright-red dark:text-off-white">
                  <font-awesome-icon icon="fa-solid fa-globe-americas" class="h-6 w-6" />
                </div>
                <div>
                  <p class="font-bold text-foreground">Lore Rica</p>
                  <Badge variant="outline" class="text-[10px]">Imersivo</Badge>
                </div>
              </div>

            </CardContent>
          </Card>
        </div>
      </div>
    </section>

    <section class="py-20 bg-background">
      <div class="container mx-auto px-6">
        <div class="text-center mb-12">
          <h2 class="text-3xl font-bold tracking-tight text-foreground">Ferramentas do Arkheion</h2>
          <p class="text-muted-foreground mt-2">Tudo o que você precisa para gerenciar seus personagens.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <Card class="hover:-translate-y-1 transition-all duration-300 shadow-sm hover:shadow-lg border-t-4 border-t-bright-red">
            <CardHeader class="text-center">
              <div class="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-full bg-bright-red/10 text-bright-red">
                <font-awesome-icon icon="fa-solid fa-file-lines" class="h-7 w-7" />
              </div>
              <CardTitle>Construtor de Fichas</CardTitle>
            </CardHeader>
            <CardContent class="text-center text-muted-foreground text-sm">
              Crie personagens passo a passo, escolhendo raças, classes e origens conforme o livro oficial.
            </CardContent>
          </Card>

          <Card class="hover:-translate-y-1 transition-all duration-300 shadow-sm hover:shadow-lg border-t-4 border-t-bright-red">
            <CardHeader class="text-center">
              <div class="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-full bg-bright-red/10 text-bright-red">
                <font-awesome-icon icon="fa-solid fa-dice-d20" class="h-7 w-7" />
              </div>
              <CardTitle>Rolagens Automáticas</CardTitle>
            </CardHeader>
            <CardContent class="text-center text-muted-foreground text-sm">
              Clique em suas perícias e ataques para rolar os dados automaticamente com todos os bônus calculados.
            </CardContent>
          </Card>

          <Card class="hover:-translate-y-1 transition-all duration-300 shadow-sm hover:shadow-lg border-t-4 border-t-bright-red">
            <CardHeader class="text-center">
              <div class="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-full bg-bright-red/10 text-bright-red">
                <font-awesome-icon icon="fa-solid fa-box-archive" class="h-7 w-7" />
              </div>
              <CardTitle>Inventário & Magias</CardTitle>
            </CardHeader>
            <CardContent class="text-center text-muted-foreground text-sm">
              Gerencie seus itens, tesouros e grimório de magias de forma organizada e fácil de acessar.
            </CardContent>
          </Card>
        </div>
      </div>
    </section>

    <AuthModal
      :isOpen="authModalAberto"
      @close="fecharAuthModal"
      @loginSuccess="onLoginSuccess"
    />

    <CriarFichaModal
      :isOpen="modalCriacaoAberto"
      @close="fecharModalCriacao"
      @criada="fichasCriada"
    />
  </div>
</template>
