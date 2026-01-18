<script setup lang="ts">
import { ref, computed } from 'vue'
import { useFichaStore } from '@/stores/ficha.store'

import AtaqueCard from './utils/AtaqueCard.vue'
import DetalhesAtaqueDialog from './utils/DetalhesAtaqueDialog.vue'
import AtaquesModal from './utils/AtaquesModal.vue'
import BarraFiltrosCombate from '../shared/BarraFiltrosCombate.vue'
import EstadoVazioCombate from '../shared/EstadoVazioCombate.vue'

const fichaStore = useFichaStore()

const detalhesAberto = ref(false)
const gerenciadorAberto = ref(false)
const ataqueSelecionado = ref<any>(null)

const filtros = ref({
  termo: '',
  raca: 'todas',
  origem: 'todas',
  classe: 'todas',
  homebrew: false
})

const ataquesFiltrados = computed(() => {
  if (!fichaStore.ficha?.ataques) return []
  let lista = fichaStore.ficha.ataques

  if (filtros.value.termo) {
    const t = filtros.value.termo.toLowerCase()
    lista = lista.filter(a => a.nome.toLowerCase().includes(t))
  }

  if (filtros.value.homebrew) {
    lista = lista.filter(a => a.homebrew)
  }

  return lista
})

function abrirDetalhes(ataque: any) {
  ataqueSelecionado.value = ataque
  detalhesAberto.value = true
}

function fecharDetalhes() {
  detalhesAberto.value = false
  ataqueSelecionado.value = null
}

function abrirGerenciador() {
  console.log("Abrindo gerenciador de ataques...")
  gerenciadorAberto.value = true
}
</script>

<template>
  <div class="space-y-4 h-full flex flex-col">

    <BarraFiltrosCombate
      v-model:filtros="filtros"
      :opcoes="opcoesFiltro"
      :exibir-botao-filtros="false"
      texto-botao="Gerenciar Ataques"
      placeholder="Buscar seus ataques..."
      @click-gerenciar="abrirGerenciador"
    />

    <div v-if="ataquesFiltrados.length > 0" class="grid grid-cols-1 md:grid-cols-2 gap-3 pb-2">
      <AtaqueCard
        v-for="ataque in ataquesFiltrados"
        :key="ataque.id"
        :ataque="ataque"
        @click="abrirDetalhes(ataque)"
      />
    </div>

    <EstadoVazioCombate
      v-else
      :mensagem="filtros.termo ? 'Nenhum ataque encontrado.' : 'Você ainda não possui ataques.'"
      texto-botao="Adicionar Ataque"
      @click-acao="abrirGerenciador"
    />

    <DetalhesAtaqueDialog
      :is-open="detalhesAberto"
      :ataque="ataqueSelecionado"
      @close="fecharDetalhes"
    />

    <AtaquesModal
      v-if="fichaStore.ficha"
      :is-open="gerenciadorAberto"
      :ficha="fichaStore.ficha"
      @close="gerenciadorAberto = false"
    />

  </div>
</template>
