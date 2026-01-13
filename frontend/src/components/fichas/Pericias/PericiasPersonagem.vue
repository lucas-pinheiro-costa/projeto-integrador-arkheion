<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useFichaStore } from '@/stores/ficha.store'
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card'

import PericiasGrid from './utils/PericiasGrid.vue'
import EditarPericiaDialog from './utils/EditarPericiaDialog.vue'

const fichaStore = useFichaStore()

interface Pericia {
  id: number
  pericia: { id: number, nome: string; [key: string]: any }
  treinado: boolean
  bonus_adicional: number
  valor_calculado?: number
  [key: string]: any
}

const props = defineProps({
  resistencias: {
    type: Array as () => Pericia[],
    default: () => []
  },
  outrasPericias: {
    type: Array as () => Pericia[],
    default: () => []
  }
})

const emit = defineEmits(['atualizarBonusPericia', 'atualizarTreinamentoPericia', 'atualizarAtributoChavePericia'])

// Estado do Modal
const modalAberto = ref(false)
const periciaSelecionada = ref<Pericia | null>(null)

// Computed para atributos
const atributosDisponiveis = computed(() => {
  if (!fichaStore.ficha) return []
  return (fichaStore.ficha as any)['atributos_ficha'] || []
})

function abrirEdicao(pericia: Pericia) {
  // Clona o objeto para o modal (para poder cancelar sem afetar a lista)
  periciaSelecionada.value = JSON.parse(JSON.stringify(pericia))
  modalAberto.value = true
}

function fecharEdicao() {
  modalAberto.value = false
  periciaSelecionada.value = null
}

function salvarEdicao(dados: { pericia: Pericia, bonus: number, treinado: boolean, atributoId: number | null }) {
  // ESTRATÉGIA SEGURA: Encontrar o objeto REAL nas listas originais usando o ID
  // Isso garante que estamos atualizando o objeto que o Vue está desenhando na tela
  let periciaReal = props.resistencias.find(p => p.id === dados.pericia.id)

  if (!periciaReal) {
    periciaReal = props.outrasPericias.find(p => p.id === dados.pericia.id)
  }

  if (!periciaReal) {
    console.error("ERRO CRÍTICO: Perícia não encontrada na lista original para atualização.")
    return
  }

  // 1. Atualizar Treinamento
  if (!!periciaReal.treinado !== !!dados.treinado) {
    periciaReal.treinado = dados.treinado
    emit('atualizarTreinamentoPericia', periciaReal)
  }

  // 2. Atualizar Bônus
  if (Number(periciaReal.bonus_adicional) !== Number(dados.bonus)) {
    periciaReal.bonus_adicional = dados.bonus
    emit('atualizarBonusPericia', periciaReal)
  }

  // 3. Atualizar Atributo Chave
  const atributoAtualId = periciaReal.atributo_chave?.[0]?.id

  if (dados.atributoId && Number(dados.atributoId) !== Number(atributoAtualId)) {
    emit('atualizarAtributoChavePericia', {
      pericia: periciaReal, // Manda o objeto real
      atributoId: Number(dados.atributoId)
    })
  }
}

// Observadores para garantir recálculos
watch(() => props.resistencias, () => {
  props.resistencias.forEach((p: any) => fichaStore.calcularValorPericia(p))
}, { deep: true })

watch(() => props.outrasPericias, () => {
  props.outrasPericias.forEach((p: any) => fichaStore.calcularValorPericia(p))
}, { deep: true })

onMounted(() => {
  fichaStore.recalcularTodasPericias()
})
</script>

<template>
  <div class="space-y-6">
    <Card>
      <CardHeader class="pb-3">
        <CardTitle class="text-lg">Resistências</CardTitle>
      </CardHeader>
      <CardContent>
        <PericiasGrid
          :lista="resistencias"
          @select="abrirEdicao"
        />
      </CardContent>
    </Card>

    <Card>
      <CardHeader class="pb-3">
        <CardTitle class="text-lg">Perícias</CardTitle>
      </CardHeader>
      <CardContent>
        <PericiasGrid
          :lista="outrasPericias"
          @select="abrirEdicao"
        />
      </CardContent>
    </Card>

    <EditarPericiaDialog
      :is-open="modalAberto"
      :pericia="periciaSelecionada"
      :atributos-disponiveis="atributosDisponiveis"
      @close="fecharEdicao"
      @save="salvarEdicao"
    />
  </div>
</template>
