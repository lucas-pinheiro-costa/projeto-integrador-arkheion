<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import FichaCard from '@/components/shared/utils/FichaCard.vue'
import CriarFichaModal from '@/components/CriarFichaModal.vue'
import BuscaAvancada from '@/components/shared/utils/BuscaAvancada.vue'
import { fichaService } from '@/services/api.service'
import type { Ficha } from '@/models/ficha.model'
import type { FiltrosBuscaAvancada } from '@/models/filtros.model'

// Logos (ajuste os caminhos se necessário)
import logomarca from '@/assets/logomarca.svg'
import logomarcaEscuro from '@/assets/logomarca_escuro.svg'

// Componentes do Projeto
import AppButton from '@/components/shared/AppButton.vue'

// Shadcn UI
import { Input } from '@/components/ui/input'
import { Card } from '@/components/ui/card'

const router = useRouter()

const fichas = ref<Ficha[]>([])
const termoBusca = ref('')
const carregando = ref(false)
const modalCriacaoAberto = ref(false)
const mostrarBuscaAvancada = ref(false)
const filtrosAtivos = ref<FiltrosBuscaAvancada | null>(null)
const isDark = ref(false)

let observer: MutationObserver | null = null
onMounted(() => {
  isDark.value = document.documentElement.classList.contains('dark')
  observer = new MutationObserver(() => {
    isDark.value = document.documentElement.classList.contains('dark')
  })
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] })

  carregarFichas()
})
onUnmounted(() => observer?.disconnect())

const currentLogo = computed(() => isDark.value ? logomarcaEscuro : logomarca)

const fichasFiltradas = computed(() => {
  if (filtrosAtivos.value) return fichas.value
  if (!termoBusca.value.trim()) return fichas.value
  const termo = termoBusca.value.toLowerCase()
  return fichas.value.filter((ficha) => ficha.nome.toLowerCase().includes(termo))
})

async function carregarFichas() {
  carregando.value = true
  try {
    fichas.value = await fichaService.listarTodas()
  } catch (error) {
    console.error('Erro ao carregar fichas:', error)
  } finally {
    carregando.value = false
  }
}

function buscarFichas() {
  filtrosAtivos.value = null
}

async function realizarBuscaAvancada(filtros: FiltrosBuscaAvancada) {
  filtrosAtivos.value = filtros
  carregando.value = true
  try {
    const temFiltrosAtivos = Object.values(filtros).some(valor => {
      if (Array.isArray(valor)) return valor.length > 0
      return valor !== undefined && valor !== null && valor !== ''
    })

    if (!temFiltrosAtivos) {
      fichas.value = await fichaService.listarTodas()
    } else {
      fichas.value = await fichaService.buscarAvancada(filtros)
    }
  } catch (error) {
    console.error('Erro ao realizar busca avançada:', error)
  } finally {
    carregando.value = false
  }
}

async function excluirFicha(fichaId: number) {
  try {
    await fichaService.excluir(fichaId)
    fichas.value = fichas.value.filter((f) => f.id !== fichaId)
  } catch (error) {
    console.error('Erro ao excluir ficha:', error)
  }
}

function acessarFicha(fichaId: number) {
  router.push(`/ficha/${fichaId}`)
}

function abrirModalCriacao() {
  modalCriacaoAberto.value = true
}

function fecharModalCriacao() {
  modalCriacaoAberto.value = false
}

function fichasCriada(novaFicha: Ficha) {
  fichas.value.unshift(novaFicha)
}
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background text-foreground">

    <div
      class="relative overflow-hidden py-12 text-center shadow-md transition-colors duration-300"
      :class="isDark ? 'bg-wine-red' : 'bg-off-white'"
    >
      <div class="absolute inset-0 opacity-10 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')]"></div>
      <div class="relative z-10 container mx-auto px-4 flex flex-col items-center">
        <img :src="currentLogo" alt="Arkheion" class="h-12 drop-shadow-md" />
        <h1
          class="mt-3 text-2xl font-bold font-title tracking-wide"
          :class="isDark ? 'text-off-white' : 'text-wine-red'"
        >
          Meus Personagens
        </h1>
        <p class="mt-2 text-sm max-w-lg mx-auto" :class="isDark ? 'text-off-white/80' : 'text-wine-red/80'">
          Gerencie seus personagens de Tormenta 20 na sua taverna pessoal.
        </p>
      </div>
    </div>

    <section class="flex-1 py-6 px-4 sm:px-6">
      <div class="container mx-auto max-w-7xl space-y-4">

        <div class="flex flex-col md:flex-row gap-3 items-stretch md:items-center justify-between">

          <div class="flex flex-1 gap-2 md:max-w-xl">
            <AppButton
                variant="tertiary"
                @click="mostrarBuscaAvancada = !mostrarBuscaAvancada"
                :class="mostrarBuscaAvancada ? 'bg-muted' : ''"
                title="Filtros Avançados"
             >
                <template #icon-left>
                  <font-awesome-icon icon="fa-solid fa-filter" />
                </template>
                Filtros Avançados
             </AppButton>

            <form @submit.prevent="buscarFichas" class="flex w-full gap-2 relative">
                <Input
                  v-model="termoBusca"
                  type="text"
                  placeholder="Buscar personagem..."
                  class="w-full"
                />
                <AppButton type="submit" variant="secondary" class="shrink-0">
                  <template #icon-left>
                    <font-awesome-icon icon="fa-solid fa-search" />
                  </template>
                  Buscar
                </AppButton>
             </form>
          </div>

          <AppButton
            @click="abrirModalCriacao"
            class="shadow-sm"
          >
            <template #icon-left>
              <font-awesome-icon icon="fa-solid fa-plus" />
            </template>
            Criar Novo Personagem
          </AppButton>
        </div>

        <div v-if="mostrarBuscaAvancada" class="animate-in fade-in slide-in-from-top-2 duration-200">
           <Card class="p-4 border-muted">
             <BuscaAvancada @busca="realizarBuscaAvancada" />
           </Card>
        </div>

        <div v-if="carregando" class="flex flex-col items-center justify-center py-20 space-y-4">
          <font-awesome-icon icon="fa-solid fa-spinner" spin class="h-8 w-8 text-wine-red dark:text-off-white" />
          <p class="text-sm text-muted-foreground">Consultando os arquivos...</p>
        </div>

        <div v-else-if="fichasFiltradas.length > 0" class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 pt-2">
          <FichaCard
            v-for="ficha in fichasFiltradas"
            :key="ficha.id"
            :ficha="ficha"
            @excluir="excluirFicha"
            @acessar="acessarFicha"
          />
        </div>

        <div v-else class="flex flex-col items-center justify-center rounded-lg border border-dashed p-8 text-center animate-in fade-in-50 mt-4">
          <div class="flex h-12 w-12 items-center justify-center rounded-full bg-muted mb-4">
            <font-awesome-icon icon="fa-solid fa-scroll" class="h-5 w-5 text-muted-foreground" />
          </div>
          <h3 class="text-lg font-semibold">Nenhum personagem encontrado</h3>
          <p class="text-sm text-muted-foreground max-w-sm mx-auto mt-1 mb-4">
            {{ termoBusca ? `Sem resultados para "${termoBusca}".` : "Sua taverna está vazia." }}
          </p>
          <AppButton v-if="!termoBusca" @click="abrirModalCriacao" variant="tertiary">
            Criar Primeiro Personagem
          </AppButton>
        </div>

        <CriarFichaModal
          :isOpen="modalCriacaoAberto"
          @close="fecharModalCriacao"
          @criada="fichasCriada"
        />
      </div>
    </section>
  </div>
</template>
