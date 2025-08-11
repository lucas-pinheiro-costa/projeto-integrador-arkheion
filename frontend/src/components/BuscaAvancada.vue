<template>
  <div class="busca-avancada">
    <div class="field">
      <label class="label">Nome do Personagem</label>
      <div class="control">
        <input
          v-model="filtros.nome"
          class="input"
          type="text"
          placeholder="Digite o nome do personagem"
        />
      </div>
    </div>

    <div class="columns">
      <div class="column">
        <div class="field">
          <label class="label">Nível Mínimo</label>
          <div class="control">
            <input
              v-model.number="filtros.nivel_min"
              class="input"
              type="number"
              min="1"
              max="20"
            />
          </div>
        </div>
      </div>
      <div class="column">
        <div class="field">
          <label class="label">Nível Máximo</label>
          <div class="control">
            <input
              v-model.number="filtros.nivel_max"
              class="input"
              type="number"
              min="1"
              max="20"
            />
          </div>
        </div>
      </div>
    </div>

    <!-- Se tivermos dados de classe carregados, exibimos os filtros de classe -->
    <div v-if="classeCarregadas" class="field">
      <label class="label">Classes</label>
      <div class="control">
        <div class="select is-multiple is-fullwidth">
          <select multiple v-model="filtros.classe">
            <option v-for="classe in classes" :key="classe.id" :value="classe.id">
              {{ classe.nome }}
            </option>
          </select>
        </div>
      </div>
    </div>

    <!-- Se tivermos dados de raça carregados, exibimos os filtros de raça -->
    <div v-if="racasCarregadas" class="field">
      <label class="label">Raças</label>
      <div class="control">
        <div class="select is-multiple is-fullwidth">
          <select multiple v-model="filtros.raca">
            <option v-for="raca in racas" :key="raca.id" :value="raca.id">
              {{ raca.nome }}
            </option>
          </select>
        </div>
      </div>
    </div>

    <!-- Se tivermos dados de origem carregados, exibimos os filtros de origem -->
    <div v-if="origensCarregadas" class="field">
      <label class="label">Origens</label>
      <div class="control">
        <div class="select is-multiple is-fullwidth">
          <select multiple v-model="filtros.origem">
            <option v-for="origem in origens" :key="origem.id" :value="origem.id">
              {{ origem.nome }}
            </option>
          </select>
        </div>
      </div>
    </div>

    <!-- Se tivermos dados de divindade carregados, exibimos os filtros de divindade -->
    <div v-if="divindadesCarregadas" class="field">
      <label class="label">Divindade</label>
      <div class="control">
        <div class="select is-fullwidth">
          <select v-model="filtros.divindade">
            <option :value="null">Qualquer</option>
            <option v-for="divindade in divindades" :key="divindade.id" :value="divindade.id">
              {{ divindade.nome }}
            </option>
          </select>
        </div>
      </div>
    </div>

    <div class="field is-grouped">
      <div class="control">
        <button @click="aplicarFiltros" class="button is-link">Buscar</button>
      </div>
      <div class="control">
        <button @click="limparFiltros" class="button is-light">Limpar</button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, defineEmits } from 'vue'
import type { FiltrosBuscaAvancada } from '@/models/filtros.model'
import { Classe, Raca, Origem, Divindade } from '@/models'
import { fichaService } from '@/services/api.service'

const emit = defineEmits(['busca'])

// Dados para os selects
const classes = ref<Classe[]>([])
const racas = ref<Raca[]>([])
const origens = ref<Origem[]>([])
const divindades = ref<Divindade[]>([])

// Estados de carregamento
const classeCarregadas = ref(false)
const racasCarregadas = ref(false)
const origensCarregadas = ref(false)
const divindadesCarregadas = ref(false)

// Filtros
const filtros = reactive<FiltrosBuscaAvancada>({
  nome: '',
  nivel_min: undefined,
  nivel_max: undefined,
  classe: [],
  raca: [],
  origem: [],
  divindade: undefined
})

// Carregar dados de referência
onMounted(async () => {
  try {
    // Aqui teríamos chamadas para APIs que trazem as classes, raças, origens e divindades
    // Por exemplo:
    const dadosCriacao = await fichaService.obterDadosCriacao()
    
    // Configurar classes
    classes.value = dadosCriacao.classes || []
    classeCarregadas.value = true
    
    // Configurar raças
    racas.value = dadosCriacao.racas || []
    racasCarregadas.value = true
    
    // Configurar origens
    origens.value = dadosCriacao.origens || []
    origensCarregadas.value = true
    
    // Configurar divindades
    divindades.value = dadosCriacao.divindades || []
    divindadesCarregadas.value = true
  } catch (error) {
    console.error('Erro ao carregar dados para a busca avançada:', error)
  }
})

function aplicarFiltros() {
  emit('busca', { ...filtros })
}

function limparFiltros() {
  Object.assign(filtros, {
    nome: '',
    nivel_min: undefined,
    nivel_max: undefined,
    classe: [],
    raca: [],
    origem: [],
    divindade: undefined
  })
  
  // Emitir busca com filtros limpos
  aplicarFiltros()
}
</script>

<style scoped>
.busca-avancada {
  padding: 1rem;
  margin-bottom: 1.5rem;
  background-color: #f5f5f5;
  border-radius: 4px;
}

.select.is-multiple select {
  height: 120px;
}
</style>
