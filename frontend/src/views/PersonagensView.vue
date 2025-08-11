<template>
  <div class="container">
    <section class="section">
      <!-- Cabeçalho com título e botão criar -->
      <div class="level">
        <div class="level-left">
          <h1 class="title is-4">Meus personagens:</h1>
        </div>
        <div class="level-right">
          <div class="buttons">
            <button @click="abrirModalCriacao" class="button is-dark">Criar personagem</button>
          </div>
        </div>
      </div>

      <hr />

      <!-- Botão para mostrar/esconder busca avançada -->
      <div class="mb-4">
        <button @click="mostrarBuscaAvancada = !mostrarBuscaAvancada" class="button is-info is-light">
          {{ mostrarBuscaAvancada ? 'Esconder busca avançada' : 'Mostrar busca avançada' }}
        </button>
      </div>

      <!-- Componente de busca avançada -->
      <BuscaAvancada v-if="mostrarBuscaAvancada" @busca="realizarBuscaAvancada" />

      <!-- Barra de pesquisa simples -->
      <form @submit.prevent="buscarFichas" class="mt-5">
        <div class="field has-addons">
          <div class="control is-expanded">
            <input
              v-model="termoBusca"
              class="input"
              type="text"
              placeholder="Digite o nome de um personagem..."
            />
          </div>
          <div class="control">
            <button class="button is-dark" type="submit">Buscar</button>
          </div>
        </div>
      </form>

      <!-- Lista de personagens -->
      <div v-if="carregando" class="has-text-centered mt-6">
        <div class="loader is-loading"></div>
        <p>Carregando personagens...</p>
      </div>

      <div v-else-if="fichasFiltradas.length > 0" class="columns mt-5 is-multiline">
        <FichaCard
          v-for="ficha in fichasFiltradas"
          :key="ficha.id"
          :ficha="ficha"
          @excluir="excluirFicha"
          @acessar="acessarFicha"
        />
      </div>

      <div v-else class="mt-5">
        <p v-if="termoBusca">Nenhum personagem encontrado com o nome "{{ termoBusca }}".</p>
        <p v-else>Nenhum personagem encontrado... Crie um agora!</p>
      </div>

      <!-- Modal de criação -->
      <CriarFichaModal
        :isOpen="modalCriacaoAberto"
        @close="fecharModalCriacao"
        @criada="fichasCriada"
      />
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import FichaCard from '@/components/FichaCard.vue'
import CriarFichaModal from '@/components/CriarFichaModal.vue'
import BuscaAvancada from '@/components/BuscaAvancada.vue'
import { fichaService } from '@/services/api.service'
import type { Ficha } from '@/models/ficha.model'
import type { FiltrosBuscaAvancada } from '@/models/filtros.model'

const router = useRouter()

const fichas = ref<Ficha[]>([])
const termoBusca = ref('')
const carregando = ref(false)
const modalCriacaoAberto = ref(false)
const mostrarBuscaAvancada = ref(false)
const filtrosAtivos = ref<FiltrosBuscaAvancada | null>(null)

const fichasFiltradas = computed(() => {
  // Se estamos usando busca avançada, retornamos as fichas completas
  if (filtrosAtivos.value) {
    return fichas.value
  }
  
  // Se estamos usando busca simples por nome
  if (!termoBusca.value.trim()) {
    return fichas.value
  }

  const termo = termoBusca.value.toLowerCase()
  return fichas.value.filter((ficha) => ficha.nome.toLowerCase().includes(termo))
})

onMounted(() => {
  carregarFichas()
})

async function carregarFichas() {
  carregando.value = true
  try {
    fichas.value = await fichaService.listarTodas()
  } catch (error) {
    console.error('Erro ao carregar fichas:', error)
    alert('Erro ao carregar suas fichas. Tente novamente.')
  } finally {
    carregando.value = false
  }
}

function buscarFichas() {
  // Limpar qualquer filtro avançado ativo
  filtrosAtivos.value = null
  
  // A busca simples é reativa através do computed fichasFiltradas
}

async function realizarBuscaAvancada(filtros: FiltrosBuscaAvancada) {
  filtrosAtivos.value = filtros
  carregando.value = true
  
  try {
    // Se todos os filtros estiverem vazios, recarregamos todas as fichas
    const temFiltrosAtivos = Object.values(filtros).some(valor => {
      if (Array.isArray(valor)) return valor.length > 0
      return valor !== undefined && valor !== null && valor !== ''
    })
    
    if (!temFiltrosAtivos) {
      // Se não tem filtros ativos, carregamos todas as fichas
      fichas.value = await fichaService.listarTodas()
    } else {
      // Se tem filtros ativos, usamos a busca avançada
      fichas.value = await fichaService.buscarAvancada(filtros)
    }
  } catch (error) {
    console.error('Erro ao realizar busca avançada:', error)
    alert('Erro ao buscar personagens. Tente novamente.')
  } finally {
    carregando.value = false
  }
}

async function excluirFicha(fichaId: number) {
  console.log('Tentando excluir ficha com ID:', fichaId)
  try {
    await fichaService.excluir(fichaId)
    console.log('Ficha excluída com sucesso, removendo da lista local')
    // Remove a ficha da lista local
    fichas.value = fichas.value.filter((f) => f.id !== fichaId)
    alert('Ficha excluída com sucesso!')
  } catch (error) {
    console.error('Erro ao excluir ficha:', error)
    alert('Erro ao excluir ficha. Tente novamente.')
  }
}

function acessarFicha(fichaId: number) {
  // Navegar para a página de detalhes da ficha
  router.push(`/ficha/${fichaId}`)
}

function abrirModalCriacao() {
  modalCriacaoAberto.value = true
}

function fecharModalCriacao() {
  modalCriacaoAberto.value = false
}

function fichasCriada(novaFicha: Ficha) {
  // Adiciona a nova ficha à lista
  fichas.value.unshift(novaFicha)
}
</script>

<style scoped>
.loader {
  border: 4px solid #f3f3f3;
  border-top: 4px solid #3498db;
  border-radius: 50%;
  width: 50px;
  height: 50px;
  animation: spin 1s linear infinite;
  margin: 0 auto;
}

@keyframes spin {
  0% {
    transform: rotate(0deg);
  }
  100% {
    transform: rotate(360deg);
  }
}
</style>
