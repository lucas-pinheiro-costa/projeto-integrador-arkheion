<script setup lang="ts">
import { onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useFichaStore } from '@/stores/ficha.store'
import { debounce } from '@/utils/debounce'

import InformacoesGerais from '@/components/fichas/InformacoesGerais/InformacoesGerais.vue'
import PericiasPersonagem from '@/components/fichas/Pericias/PericiasPersonagem.vue'
import CombateContainer from '@/components/fichas/CombateContainer/CombateContainer.vue'

const route = useRoute()
const fichaStore = useFichaStore()

async function carregarDadosFicha(id: number) {
  try {
    await fichaStore.carregarFicha(id)
    fichaStore.recalcularTodasPericias()
  } catch (error) {
    // Tratamento de erro silencioso ou notificação de UI se necessário
  }
}

onMounted(() => {
  const fichaId = Number(route.params.id)
  if (fichaId) {
    carregarDadosFicha(fichaId)
  }
})

// Recarrega se a rota mudar (ex: navegar entre personagens sem recarregar a página)
watch(() => route.params.id, (newId) => {
  if (newId) carregarDadosFicha(Number(newId))
})

// Handlers de interação
function logAlteracao(c: string, v: any) {
  fichaStore.alterarValor(c, v)
}

function logSalvar() {
  fichaStore.salvarRecursos()
}

const handleAtualizarBonus = debounce((p: any) => {
  fichaStore.atualizarBonusAdicional(p)
}, 1000)

function handleAtualizarTreinamento(p: any) {
  fichaStore.atualizarTreinamento(p)
}

function handleAtualizarAtributoChave(d: any) {
  fichaStore.atualizarAtributoChave(d.pericia, d.atributoId)
}
</script>

<template>
  <div class="min-h-screen w-full bg-background p-4 md:p-6 flex flex-col">

    <div v-if="fichaStore.loading" class="flex-1 flex items-center justify-center">
      <div class="animate-spin h-8 w-8 border-4 border-primary border-t-transparent rounded-full"></div>
    </div>

    <div v-else-if="fichaStore.ficha" class="grid grid-cols-1 lg:grid-cols-3 gap-6 items-stretch">

      <div>
        <InformacoesGerais
          :ficha="fichaStore.ficha"
          :classes-do-personagem="fichaStore.classesDoPersonagem"
          :vida-maxima-calculada="fichaStore.vidaMaximaCalculada"
          :mana-maxima-calculada="fichaStore.manaMaximaCalculada"
          @alterar-valor="logAlteracao"
          @salvar-recursos="logSalvar"
        />
      </div>

      <div class="relative h-full min-h-[500px]">
        <div class="absolute inset-0">
          <PericiasPersonagem
            :resistencias="fichaStore.resistencias"
            :outras-pericias="fichaStore.outrasPericias"
            @atualizar-bonus-pericia="handleAtualizarBonus"
            @atualizar-treinamento-pericia="handleAtualizarTreinamento"
            @atualizar-atributo-chave-pericia="handleAtualizarAtributoChave"
          />
        </div>
      </div>

      <div class="relative h-full min-h-[500px]">
        <div class="absolute inset-0">
          <CombateContainer />
        </div>
      </div>

    </div>
  </div>
</template>
