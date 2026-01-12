<template>
  <!-- Loading state -->
  <div v-if="fichaStore.loading" class="container has-text-centered mt-6">
    <p class="title is-4">🔄 Carregando dados da ficha...</p>
    <progress class="progress is-large is-primary" max="100"></progress>
  </div>

  <!-- Error state -->
  <div v-else-if="fichaStore.error" class="container has-text-centered mt-6">
    <div class="notification is-danger">
      <p class="title is-4">❌ {{ fichaStore.error }}</p>
    </div>
  </div>

  <!-- Main content -->
  <section v-else-if="fichaStore.ficha" class="section">
    <div class="container mt-5">
      <div class="columns">

        <!-- Coluna Esquerda: Informações Gerais -->
        <div class="column is-one-third">
          <InformacoesGerais 
            :ficha="fichaStore.ficha"
            :classes-do-personagem="fichaStore.classesDoPersonagem"
            :vida-maxima-calculada="fichaStore.vidaMaximaCalculada"
            :mana-maxima-calculada="fichaStore.manaMaximaCalculada"
            @alterar-valor="fichaStore.alterarValor"
            @salvar-recursos="debouncedSalvarRecursos"
          />
        </div>

        <!-- Coluna Central: Perícias -->
        <div class="column is-one-quarter">
          <PericiasPersonagem 
            :resistencias="fichaStore.resistencias"
            :outras-pericias="fichaStore.outrasPericias"
            @atualizar-bonus-pericia="atualizarBonusPericia"
            @atualizar-treinamento-pericia="atualizarTreinamentoPericia"
            @atualizar-atributo-chave-pericia="atualizarAtributoChavePericia"
          />
        </div>

        <!-- Coluna Direita: Abas (Combate, Habilidades, etc.) -->
        <div class="column">
          <AbasPersonagem 
            :ficha="fichaStore.ficha"
            :active-tab="fichaStore.activeTab"
            @selecionar-aba="fichaStore.selecionarAba"
            @atualizar-ficha="recarregarFicha"
          />
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useFichaStore } from '@/stores/ficha.store'
import { debounce } from '@/utils/debounce'
import { InformacoesGerais, PericiasPersonagem, AbasPersonagem } from '@/components/ficha'

const route = useRoute()
const fichaStore = useFichaStore()

// Debounced functions para evitar muitas requisições
const debouncedSalvarRecursos = debounce(() => {
  fichaStore.salvarRecursos()
}, 1000)

// Função para atualizar o bônus com cálculo imediato do valor
function atualizarBonusPericia(pericia: any) {
  // O valor já foi atualizado e calculado no componente filho
  // Apenas salva no backend com debounce
  debouncedAtualizarBonus(pericia)
}

// Função para atualizar o treinamento com cálculo imediato do valor
function atualizarTreinamentoPericia(pericia: any) {
  // O valor já foi atualizado e calculado no componente filho
  // Salva o treinamento no backend imediatamente
  fichaStore.atualizarTreinamento(pericia)
}

const debouncedAtualizarBonus = debounce((pericia: any) => {
  fichaStore.atualizarBonusAdicional(pericia)
}, 1000)

// Função para atualizar o atributo chave com cálculo imediato do valor
function atualizarAtributoChavePericia(dados: { pericia: any, atributoId: number }) {
  // Atualiza imediatamente e salva no backend
  fichaStore.atualizarAtributoChave(dados.pericia, dados.atributoId)
}

// Função para recarregar a ficha quando ocorrerem alterações importantes
async function recarregarFicha() {
  // Recarregar a ficha atual
  if (fichaStore.ficha?.id) {
    await fichaStore.carregarFicha(fichaStore.ficha.id);
    
    // Recalcular perícias após recarregar
    fichaStore.recalcularTodasPericias();
  }
}

onMounted(async () => {
  // Pega o ID da rota se disponível, senão usa ID fixo como no Angular
  const fichaId = route.params.id ? Number(route.params.id) : 5
  await fichaStore.carregarFicha(fichaId)
  
  // Garante que todos os valores das perícias estão calculados após o carregamento
  fichaStore.recalcularTodasPericias()
})
</script>

<style scoped>
/* Melhorias na aparência geral */
.box {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border-radius: 8px;
}

/* Responsive adjustments */
@media (max-width: 768px) {
  .columns {
    display: block;
  }
  
  .column {
    width: 100% !important;
    margin-bottom: 1rem;
  }
}
</style>
