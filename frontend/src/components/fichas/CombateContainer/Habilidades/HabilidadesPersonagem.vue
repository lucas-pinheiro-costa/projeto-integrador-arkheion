<script setup lang="ts">
import { ref, computed } from 'vue'
import { useFichaStore } from '@/stores/ficha.store'

// Componentes
import HabilidadeCard from './utils/HabilidadeCard.vue'
import DetalhesHabilidadeDialog from './utils/DetalhesHabilidadeDialog.vue'
import HabilidadesModal from './utils/HabilidadesModal.vue'
import BarraFiltrosCombate from '../shared/BarraFiltrosCombate.vue'
import EstadoVazioCombate from '../shared/EstadoVazioCombate.vue'

const fichaStore = useFichaStore()

// Estado
const detalhesAberto = ref(false)
const gerenciadorAberto = ref(false)
const habilidadeSelecionada = ref<any>(null)

// Filtros Locais
const filtros = ref({
  termo: '',
  raca: 'todas',
  origem: 'todas',
  classe: 'todas',
  homebrew: false
})

// --- LÓGICA DE POPULAR FILTROS (CORREÇÃO) ---
const opcoesFiltro = computed(() => {
  const habilidades = fichaStore.ficha?.habilidades || []

  // Maps para garantir valores únicos
  const racasMap = new Map()
  const origensMap = new Map()
  const classesMap = new Map()

  habilidades.forEach((h: any) => {
    // Extrai Raça
    if ((h.origem === 'rc' || h.raca_pers) && h.raca_pers) {
      racasMap.set(h.raca_pers.id, h.raca_pers)
    }
    // Extrai Origem
    if ((h.origem === 'or' || h.origem_pers) && h.origem_pers) {
      origensMap.set(h.origem_pers.id, h.origem_pers)
    }
    // Extrai Classe
    if ((h.origem === 'cl' || h.classe_pers) && h.classe_pers) {
      classesMap.set(h.classe_pers.id, h.classe_pers)
    }
  })

  return {
    racas: Array.from(racasMap.values()),
    origens: Array.from(origensMap.values()),
    classes: Array.from(classesMap.values())
  }
})

// Lista Filtrada
const habilidadesFiltradas = computed(() => {
  if (!fichaStore.ficha?.habilidades) return []
  let lista = fichaStore.ficha.habilidades

  // 1. Filtro Texto
  if (filtros.value.termo) {
    const t = filtros.value.termo.toLowerCase()
    lista = lista.filter(h => h.nome.toLowerCase().includes(t))
  }

  // 2. Filtro Raça
  if (filtros.value.raca && filtros.value.raca !== 'todas') {
    lista = lista.filter(h => h.raca_pers?.id === Number(filtros.value.raca))
  }

  // 3. Filtro Origem
  if (filtros.value.origem && filtros.value.origem !== 'todas') {
    lista = lista.filter(h => h.origem_pers?.id === Number(filtros.value.origem))
  }

  // 4. Filtro Classe
  if (filtros.value.classe && filtros.value.classe !== 'todas') {
    lista = lista.filter(h => h.classe_pers?.id === Number(filtros.value.classe))
  }

  // 5. Filtro Homebrew
  if (filtros.value.homebrew) {
    lista = lista.filter(h => h.homebrew)
  }

  return lista
})

function abrirDetalhes(habilidade: any) {
  habilidadeSelecionada.value = habilidade
  detalhesAberto.value = true
}

function fecharDetalhes() {
  detalhesAberto.value = false
  habilidadeSelecionada.value = null
}

function abrirGerenciador() {
  console.log("Abrindo gerenciador de habilidades...") // Debug
  gerenciadorAberto.value = true
}

function handleHabilidadeAdicionada() {
  // A store atualiza a ficha, mas podemos forçar algo aqui se precisar
  // O computed reagirá automaticamente
}
</script>

<template>
  <div class="space-y-4 h-full flex flex-col">

    <BarraFiltrosCombate
      v-model:filtros="filtros"
      :opcoes="opcoesFiltro"
      :exibir-botao-filtros="true"
      texto-botao="Gerenciar Habilidades"
      placeholder="Buscar suas habilidades..."
      @click-gerenciar="abrirGerenciador"
    />

    <div v-if="habilidadesFiltradas.length > 0" class="grid grid-cols-1 md:grid-cols-2 gap-3 pb-2">
      <HabilidadeCard
        v-for="habilidade in habilidadesFiltradas"
        :key="habilidade.id"
        :habilidade="habilidade"
        @click="abrirDetalhes(habilidade)"
      />
    </div>

    <EstadoVazioCombate
      v-else
      :mensagem="filtros.termo ? 'Nenhuma habilidade encontrada.' : 'Seu grimório está vazio.'"
      texto-botao="Adicionar Habilidade"
      @click-acao="abrirGerenciador"
    />

    <DetalhesHabilidadeDialog
      :is-open="detalhesAberto"
      :habilidade="habilidadeSelecionada"
      @close="fecharDetalhes"
    />

    <HabilidadesModal
      v-if="fichaStore.ficha"
      :is-open="gerenciadorAberto"
      :ficha="fichaStore.ficha"
      @close="gerenciadorAberto = false"
      @habilidade-adicionada="handleHabilidadeAdicionada"
      @habilidade-removida="handleHabilidadeAdicionada"
    />

  </div>
</template>
