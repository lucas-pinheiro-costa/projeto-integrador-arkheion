<template>
  <div class="box">
    <!-- Barra de Navegação das Abas -->
    <nav class="navbar mb-4">
      <a 
        class="button" 
        :class="{ 'is-link': activeTab === 'combate' }" 
        @click="selecionarAba('combate')"
      >
        Combate
      </a>
      <a 
        class="button ml-2" 
        :class="{ 'is-link': activeTab === 'habilidades' }" 
        @click="selecionarAba('habilidades')"
      >
        Habilidades
      </a>
      <a 
        class="button ml-2" 
        disabled
      >
        Magias
      </a>
      <a 
        class="button ml-2" 
        disabled
      >
        Equipamentos
      </a>
      <a 
        class="button ml-2" 
        disabled
      >
        Descrição
      </a>
    </nav>
    <hr>

    <!-- Conteúdo da Aba de Combate -->
    <div v-if="activeTab === 'combate'">
      <!-- Barra de pesquisa -->
      <div class="field has-addons mt-3">
        <div class="control is-expanded">
          <input class="input" type="text" placeholder="Digite aqui o nome do ataque..." v-model="filtroAtaque">
        </div>
        <div class="control">
          <button class="button is-light">
            <span>Buscar ataque</span>
          </button>
        </div>
      </div>

      <div class="is-flex is-justify-content-flex-end">
        <div class="buttons">
          <button class="button is-dark is-small" style="margin-top: 20px;">Novo ataque</button>
        </div>
      </div>

      <h3 class="title is-5">Ataques</h3>
      <div v-if="ficha.ataques && ficha.ataques.length > 0">
        <ul>
          <li v-for="ataque in ataquesFilterados" :key="ataque.id">
            <div class="box mt-4">
              <h4 class="title is-5">{{ ataque.nome }}</h4>
              <ul class="is-size-6" style="list-style-type: none; margin-left: 0;">
                <li><strong>Perícia:</strong> {{ ataque.pericia?.nome }}</li>
                <li><strong>Dano:</strong> {{ ataque.dano }} ({{ ataque.tipo_dano }})</li>
              </ul>
              <div class="level" style="margin-top: 20px;">
                <div class="level-left">
                  <button class="button is-small is-danger is-dark">
                    <span>Excluir ataque</span>
                  </button>
                </div>
                <div class="level-right">
                  <button class="button is-small is-light">
                    <span>Mostrar descrição</span>
                  </button>
                </div>
              </div>
            </div>
          </li>
        </ul>
      </div>
      <div v-else>
        <p>Nenhum ataque encontrado.</p>
      </div>
    </div>

    <!-- Conteúdo da Aba de Habilidades -->
    <div v-if="activeTab === 'habilidades'">
      <!-- Barra de pesquisa -->
      <div class="field has-addons mt-3">
        <div class="control is-expanded">
          <input class="input" type="text" placeholder="Digite aqui o nome da habilidade..." v-model="filtroHabilidade">
        </div>
        <div class="control">
          <button class="button is-light">
            <span>Buscar habilidade</span>
          </button>
        </div>
      </div>

      <div class="is-flex is-justify-content-flex-end">
        <div class="buttons">
          <button class="button is-dark is-small" style="margin-top: 20px;">Adicionar habilidade</button>
        </div>
      </div>

      <h3 class="title is-5">Habilidades</h3>
      <div v-if="ficha.habilidades && ficha.habilidades.length > 0">
        <ul>
          <li v-for="habilidade in habilidadesFilteradas" :key="habilidade.id">
            <div class="box mt-4">
              <h4 class="title is-5">{{ habilidade.nome }}</h4>
              <p class="is-size-6">
                <strong>Descrição:</strong> {{ habilidade.descricao }}
              </p>
              <div class="level" style="margin-top: 20px;">
                <div class="level-left">
                  <button class="button is-small is-danger is-dark">
                    <span>Remover habilidade</span>
                  </button>
                </div>
              </div>
            </div>
          </li>
        </ul>
      </div>
      <div v-else>
        <p>Nenhuma habilidade encontrada.</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

const props = defineProps({
  ficha: {
    type: Object,
    required: true
  },
  activeTab: {
    type: String,
    default: 'combate'
  }
})

const emit = defineEmits(['selecionarAba'])

const filtroAtaque = ref('')
const filtroHabilidade = ref('')

const ataquesFilterados = computed(() => {
  if (!props.ficha.ataques) return []
  
  if (!filtroAtaque.value) return props.ficha.ataques
  
  return props.ficha.ataques.filter((ataque: any) => 
    ataque.nome.toLowerCase().includes(filtroAtaque.value.toLowerCase())
  )
})

const habilidadesFilteradas = computed(() => {
  if (!props.ficha.habilidades) return []
  
  if (!filtroHabilidade.value) return props.ficha.habilidades
  
  return props.ficha.habilidades.filter((habilidade: any) => 
    habilidade.nome.toLowerCase().includes(filtroHabilidade.value.toLowerCase())
  )
})

function selecionarAba(aba: string) {
  emit('selecionarAba', aba)
}
</script>

<style scoped>
/* Estilo para os botões das abas */
.navbar .button {
  border: none;
  background: #f5f5f5;
  transition: all 0.3s;
}

.navbar .button.is-link {
  background: #3273dc;
  color: white;
}

.navbar .button:not(.is-link):hover {
  background: #e8e8e8;
}

/* Lista sem pontos */
ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

li {
  margin-bottom: 0.5rem;
}

/* Botões */
.buttons {
  margin-bottom: 0.5rem;
}

.button.is-dark.is-small {
  background-color: #363636;
  color: white;
}
</style>
