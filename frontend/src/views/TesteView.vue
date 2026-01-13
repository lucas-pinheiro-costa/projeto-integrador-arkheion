<script setup lang="ts">
import { onMounted } from 'vue'
import { useFichaStore } from '@/stores/ficha.store'
import { debounce } from '@/utils/debounce'

// Componentes Refatorados
import InformacoesGerais from '@/components/fichas/InformacoesGerais/InformacoesGerais.vue'
import PericiasPersonagem from '@/components/fichas/Pericias/PericiasPersonagem.vue'

const fichaStore = useFichaStore()

// --- Inicialização ---
onMounted(async () => {
  console.log("🔄 Iniciando carregamento da ficha 15...")
  try {
    await fichaStore.carregarFicha(15)

    // Garante que os cálculos iniciais (PV, PM, Perícias) estejam corretos
    fichaStore.recalcularTodasPericias()

    console.log("✅ Ficha carregada e calculada!")
  } catch (error) {
    console.error("❌ Erro ao carregar ficha:", error)
  }
})

// --- Handlers de Informações Gerais ---
function logAlteracao(campo: string, valor: any) {
  // Atualiza na store (que atualiza o backend)
  fichaStore.alterarValor(campo, valor)
}

function logSalvar() {
  fichaStore.salvarRecursos()
}

// --- Handlers de Perícias ---

// 1. Atualizar Bônus (Com Debounce para não spammar API)
const debouncedAtualizarBonus = debounce((pericia: any) => {
  console.log(`💾 Salvando bônus da perícia ${pericia.pericia.nome}...`)
  fichaStore.atualizarBonusAdicional(pericia)
}, 1000)

function handleAtualizarBonus(pericia: any) {
  // A atualização visual já aconteceu no componente filho via v-model local
  // Aqui apenas agendamos o salvamento
  debouncedAtualizarBonus(pericia)
}

// 2. Atualizar Treinamento (Salvar imediato, é um clique único)
function handleAtualizarTreinamento(pericia: any) {
  console.log(`💾 Salvando treinamento de ${pericia.pericia.nome}...`)
  fichaStore.atualizarTreinamento(pericia)
}

// 3. Atualizar Atributo Chave (Salvar imediato)
function handleAtualizarAtributoChave(dados: { pericia: any, atributoId: number }) {
  console.log(`💾 Alterando atributo chave de ${dados.pericia.pericia.nome}...`)
  fichaStore.atualizarAtributoChave(dados.pericia, dados.atributoId)
}

</script>

<template>
  <div class="min-h-screen bg-background p-4 md:p-8 flex justify-center items-start">
    <div class="w-full max-w-7xl space-y-6">

      <div class="mb-8 text-center space-y-2">
        <h1 class="text-3xl font-bold tracking-tighter">Ambiente de Teste Integrado</h1>
        <p class="text-muted-foreground">
          Visualizando Ficha ID <span class="font-mono bg-muted px-1 rounded">15</span>
        </p>
      </div>

      <div v-if="fichaStore.loading" class="flex flex-col items-center justify-center py-12 space-y-4">
        <div class="h-8 w-8 animate-spin rounded-full border-4 border-primary border-t-transparent"></div>
        <p class="text-muted-foreground">Carregando dados...</p>
      </div>

      <div v-else-if="fichaStore.error" class="p-4 rounded-lg bg-destructive/10 text-destructive text-center">
        <p class="font-bold">Erro:</p>
        <p>{{ fichaStore.error }}</p>
      </div>

      <div v-else-if="fichaStore.ficha" class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">

        <div class="lg:col-span-4 xl:col-span-4 space-y-6">
          <InformacoesGerais
            :ficha="fichaStore.ficha"
            :classes-do-personagem="fichaStore.classesDoPersonagem"
            :vida-maxima-calculada="fichaStore.vidaMaximaCalculada"
            :mana-maxima-calculada="fichaStore.manaMaximaCalculada"
            @alterar-valor="logAlteracao"
            @salvar-recursos="logSalvar"
          />
        </div>

        <div class="lg:col-span-8 xl:col-span-8 space-y-6">
          <PericiasPersonagem
            :resistencias="fichaStore.resistencias"
            :outras-pericias="fichaStore.outrasPericias"
            @atualizar-bonus-pericia="handleAtualizarBonus"
            @atualizar-treinamento-pericia="handleAtualizarTreinamento"
            @atualizar-atributo-chave-pericia="handleAtualizarAtributoChave"
          />
        </div>

      </div>

    </div>
  </div>
</template>
