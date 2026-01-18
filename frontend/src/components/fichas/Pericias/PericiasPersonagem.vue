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
  resistencias: { type: Array as () => Pericia[], default: () => [] },
  outrasPericias: { type: Array as () => Pericia[], default: () => [] }
})

const emit = defineEmits(['atualizarBonusPericia', 'atualizarTreinamentoPericia', 'atualizarAtributoChavePericia'])

const modalAberto = ref(false)
const periciaSelecionada = ref<Pericia | null>(null)

const atributosDisponiveis = computed(() => {
  if (!fichaStore.ficha) return []
  return (fichaStore.ficha as any)['atributos_ficha'] || []
})

function abrirEdicao(pericia: Pericia) {
  periciaSelecionada.value = JSON.parse(JSON.stringify(pericia))
  modalAberto.value = true
}

function fecharEdicao() {
  modalAberto.value = false
  periciaSelecionada.value = null
}

function salvarEdicao(dados: any) {
  let periciaReal = props.resistencias.find(p => p.id === dados.pericia.id)
  if (!periciaReal) periciaReal = props.outrasPericias.find(p => p.id === dados.pericia.id)

  if (!periciaReal) return

  if (!!periciaReal.treinado !== !!dados.treinado) {
    periciaReal.treinado = dados.treinado
    emit('atualizarTreinamentoPericia', periciaReal)
  }
  if (Number(periciaReal.bonus_adicional) !== Number(dados.bonus)) {
    periciaReal.bonus_adicional = dados.bonus
    emit('atualizarBonusPericia', periciaReal)
  }
  const atributoAtualId = periciaReal.atributo_chave?.[0]?.id
  if (dados.atributoId && Number(dados.atributoId) !== Number(atributoAtualId)) {
    emit('atualizarAtributoChavePericia', { pericia: periciaReal, atributoId: Number(dados.atributoId) })
  }
}

watch(() => props.resistencias, () => props.resistencias.forEach((p: any) => fichaStore.calcularValorPericia(p)), { deep: true })
watch(() => props.outrasPericias, () => props.outrasPericias.forEach((p: any) => fichaStore.calcularValorPericia(p)), { deep: true })

onMounted(() => { fichaStore.recalcularTodasPericias() })
</script>

<template>
  <Card class="w-full h-full flex flex-col overflow-hidden bg-card border-border">

    <CardHeader class="py-4 px-4 shrink-0 border-b">
      <div class="flex items-center justify-between">
        <CardTitle class="text-xl font-title text-primary dark:text-foreground uppercase tracking-wide">
          Perícias
        </CardTitle>
      </div>
    </CardHeader>

    <CardContent class="flex-1 overflow-y-auto custom-scrollbar p-4 bg-muted/5">

      <div class="space-y-6">
        <div v-if="resistencias.length > 0">
          <h3 class="text-sm font-bold text-muted-foreground uppercase tracking-wider mb-3 pl-1">
            Resistências
          </h3>
          <PericiasGrid :lista="resistencias" @select="abrirEdicao" />
        </div>

        <div v-if="outrasPericias.length > 0">
          <h3 class="text-sm font-bold text-muted-foreground uppercase tracking-wider mb-3 pl-1">
            Perícias
          </h3>
          <PericiasGrid :lista="outrasPericias" @select="abrirEdicao" />
        </div>
      </div>

    </CardContent>

    <EditarPericiaDialog
      :is-open="modalAberto"
      :pericia="periciaSelecionada"
      :atributos-disponiveis="atributosDisponiveis"
      @close="fecharEdicao"
      @save="salvarEdicao"
    />
  </Card>
</template>
