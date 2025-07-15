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
          <div class="box">
            <!-- Cabeçalho do Personagem -->
            <div class="level">
              <div class="level-left">
                <strong class="title is-5">{{ fichaStore.ficha.nome }} - Nível {{ fichaStore.ficha.nivel }}</strong>
              </div>
              <div class="level-right">
                <button class="button is-primary is-small">
                  Subir de Nível
                </button>
              </div>
            </div>
            
            <!-- Informações Básicas -->
            <ul>
              <li>
                <strong>Raça: </strong>
                <span v-if="fichaStore.ficha.racas.length > 0">{{ fichaStore.ficha.racas[0].nome }}</span>
                <span v-else>Não definida</span>
              </li>
              <li>
                <strong>Origem: </strong>
                <span v-if="fichaStore.ficha.origens.length > 0">{{ fichaStore.ficha.origens[0].nome }}</span>
                <span v-else>Não definida</span>
              </li>
              <li>
                <strong>Classe(s): </strong>
                <span v-if="fichaStore.classesDoPersonagem.length > 0">
                  <span v-for="(nc, index) in fichaStore.classesDoPersonagem" :key="nc.id">
                    {{ nc.classe?.nome }} (Nível: {{ nc.nivel }})
                    {{ index < fichaStore.classesDoPersonagem.length - 1 ? ', ' : '' }}
                  </span>
                </span>
                <span v-else>Nenhuma</span>
              </li>
              <li>
                <strong>Divindade: </strong>
                {{ fichaStore.ficha.divindade?.nome || 'Nenhuma' }}
              </li>
            </ul>
            <hr>

            <!-- Atributos -->
            <div class="level">
              <div class="level-left">
                <strong class="title is-6">Atributos:</strong>
              </div>
            </div>

            <div v-if="fichaStore.ficha && (fichaStore.ficha as any)['atributos_ficha']?.length > 0">
              <div class="columns mt-1 is-multiline">
                <div 
                  class="column is-one-third has-text-centered" 
                  v-for="attr in (fichaStore.ficha as any)['atributos_ficha']" 
                  :key="attr.id"
                >
                  <div class="box">
                    <span><strong>{{ attr.atributo?.nome?.toUpperCase() }}</strong></span>
                    <input class="input has-text-centered" type="number" :value="attr.valor" readonly>
                  </div>
                </div>
              </div>
            </div>
            <div v-else>
              <p class="is-size-7 has-text-grey">Nenhum atributo encontrado para esta ficha.</p>
            </div>
            <hr>

            <!-- Vida e Mana -->
            <strong class="title is-6">Vida e Mana:</strong>
            
            <!-- Barra de Vida -->
            <div class="column has-text-centered">
              <strong>Vida</strong>
              <div class="custom-bar-red">
                <button @click="fichaStore.alterarValor('vida_atual', -5)">&laquo;</button>
                <button @click="fichaStore.alterarValor('vida_atual', -1)">&lsaquo;</button>
                
                <input 
                  class="input is-transparent" 
                  type="number" 
                  v-model.number="(fichaStore.ficha as any).vida_atual"
                  @input="debouncedSalvarRecursos"
                />
                    
                <p class="mx-2">/</p>
                <input 
                  class="input is-transparent" 
                  type="number" 
                  :value="fichaStore.vidaMaximaCalculada" 
                  readonly
                />
                <button @click="fichaStore.alterarValor('vida_atual', 1)">&rsaquo;</button>
                <button @click="fichaStore.alterarValor('vida_atual', 5)">&raquo;</button>
              </div>
            </div>
            
            <!-- Barra de Mana -->
            <div class="column has-text-centered">
              <strong>Mana</strong>
              <div class="custom-bar-blue">
                <button @click="fichaStore.alterarValor('mana_atual', -5)">&laquo;</button>
                <button @click="fichaStore.alterarValor('mana_atual', -1)">&lsaquo;</button>
                
                <input 
                  class="input is-transparent" 
                  type="number" 
                  v-model.number="(fichaStore.ficha as any).mana_atual"
                  @input="debouncedSalvarRecursos"
                />
                    
                <p class="mx-2">/</p>
                <input 
                  class="input is-transparent" 
                  type="number" 
                  :value="fichaStore.manaMaximaCalculada" 
                  readonly
                />
                <button @click="fichaStore.alterarValor('mana_atual', 1)">&rsaquo;</button>
                <button @click="fichaStore.alterarValor('mana_atual', 5)">&raquo;</button>
              </div>
            </div>

            <hr>
            
            <!-- Outros Status -->
            <strong class="title is-6">Outros:</strong>
            <div class="columns">
              <div class="column is-half">
                <strong>Deslocamento</strong>
                <input 
                  class="input is-small" 
                  type="text" 
                  :value="fichaStore.ficha.deslocamento" 
                  readonly
                />
              </div>
              <div class="column is-half">
                <strong>Tamanho</strong>
                <input 
                  class="input is-small" 
                  type="text" 
                  :value="fichaStore.ficha.tamanho" 
                  readonly
                />
              </div>
            </div>
            
            <!-- Proficiências -->
            <div class="columns">
              <div class="column is-full">
                <strong>Proficiências</strong>
                <textarea 
                  class="textarea is-small" 
                  type="text" 
                  placeholder="Proficiências do personagem..." 
                  readonly
                >{{ fichaStore.classesDoPersonagem.map((c: any) => c.classe?.proficiencia || '').join(', ') }}</textarea>
              </div>
            </div>
            
            <!-- CA e CD -->
            <div class="columns">
              <div class="column is-half has-text-centered">
                <div class="box">
                  <strong>CA</strong>
                  <input 
                    class="input is-large has-text-centered" 
                    type="text" 
                    :value="fichaStore.ficha.ca" 
                    readonly
                  />
                </div>
              </div>
              <div class="column is-half has-text-centered">
                <div class="box">
                  <strong>CD</strong>
                  <input 
                    class="input is-large has-text-centered" 
                    type="text" 
                    :value="fichaStore.ficha.cd" 
                    readonly
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Coluna Central: Perícias -->
        <div class="column is-one-quarter">
          
          <!-- Secção de Resistências -->
          <div class="box">
            <strong class="title is-5">Resistências</strong>
            <div v-if="fichaStore.resistencias.length > 0">
              <ul>
                <li v-for="pericia in fichaStore.resistencias" :key="pericia.id" class="mt-2">
                  <article class="box py-2">
                    <div class="level">
                      <div class="level-left">
                        <span class="is-size-7">
                          <strong>{{ pericia.pericia?.nome }}</strong>
                        </span>
                      </div>
                      <div class="level-item">
                        <input 
                          class="input is-small has-text-centered" 
                          type="number" 
                          :value="(pericia as any).valor_calculado" 
                          style="width: 50px;" 
                          readonly
                        />
                        <input 
                          class="input is-small has-text-centered ml-1" 
                          type="number" 
                          style="width: 50px;"
                          v-model.number="(pericia as any).bonus_adicional"
                          @input="atualizarBonusPericia(pericia)"
                        />
                      </div>
                      <div class="level-right">
                        <label class="checkbox">
                          <input 
                            type="checkbox" 
                            v-model="(pericia as any).treinado" 
                            @change="atualizarTreinamentoPericia(pericia)"
                          />
                        </label>
                      </div>
                    </div>
                  </article>
                </li>
              </ul>
            </div>
            <div v-else>
              <p class="is-size-7 has-text-grey mt-2">Nenhuma resistência encontrada.</p>
            </div>
          </div>

          <!-- Secção de Outras Perícias -->
          <div class="box mt-4">
            <strong class="title is-5">Perícias</strong>
            <div v-if="fichaStore.outrasPericias.length > 0">
              <ul>
                <li v-for="pericia in fichaStore.outrasPericias" :key="pericia.id" class="mt-2">
                  <article class="box py-2">
                    <div class="level">
                      <div class="level-left">
                        <span class="is-size-7">
                          <strong>{{ pericia.pericia?.nome }}</strong>
                        </span>
                      </div>
                      <div class="level-item">
                        <input 
                          class="input is-small has-text-centered" 
                          type="number" 
                          :value="(pericia as any).valor_calculado" 
                          style="width: 50px;" 
                          readonly
                        />
                        <input 
                          class="input is-small has-text-centered ml-1" 
                          type="number" 
                          style="width: 50px;"
                          v-model.number="(pericia as any).bonus_adicional"
                          @input="atualizarBonusPericia(pericia)"
                        />
                      </div>
                      <div class="level-right">
                        <label class="checkbox">
                          <input 
                            type="checkbox" 
                            v-model="(pericia as any).treinado" 
                            @change="atualizarTreinamentoPericia(pericia)"
                          />
                        </label>
                      </div>
                    </div>
                  </article>
                </li>
              </ul>
            </div>
            <div v-else>
              <p class="is-size-7 has-text-grey mt-2">Nenhuma outra perícia encontrada.</p>
            </div>
          </div>
        </div>

        <!-- Coluna Direita: Abas (Combate, Habilidades, etc.) -->
        <div class="column">
          <div class="box">
            <!-- Barra de Navegação das Abas -->
            <nav class="navbar mb-4">
              <a 
                class="button" 
                :class="{ 'is-link': fichaStore.activeTab === 'combate' }" 
                @click="fichaStore.selecionarAba('combate')"
              >
                Combate
              </a>
              <a 
                class="button ml-2" 
                :class="{ 'is-link': fichaStore.activeTab === 'habilidades' }" 
                @click="fichaStore.selecionarAba('habilidades')"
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
            <div v-if="fichaStore.activeTab === 'combate'">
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
              <div v-if="fichaStore.ficha.ataques.length > 0">
                <ul>
                  <li v-for="ataque in fichaStore.ficha.ataques" :key="ataque.id">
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
            <div v-if="fichaStore.activeTab === 'habilidades'">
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
              <div v-if="fichaStore.ficha.habilidades.length > 0">
                <ul>
                  <li v-for="habilidade in fichaStore.ficha.habilidades" :key="habilidade.id">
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
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { useFichaStore } from '@/stores/ficha.store'
import { debounce } from '@/utils/debounce'

const route = useRoute()
const fichaStore = useFichaStore()

// Variáveis para filtro de ataques e habilidades
const filtroAtaque = ref('')
const filtroHabilidade = ref('')

// Debounced functions para evitar muitas requisições
const debouncedSalvarRecursos = debounce(() => {
  fichaStore.salvarRecursos()
}, 1000)

// Função para atualizar o bônus com cálculo imediato do valor
function atualizarBonusPericia(pericia: any) {
  // Pré-cálculo imediato do valor para atualização visual instantânea
  fichaStore.calcularValorPericia(pericia)
  
  // Debounce para evitar muitas requisições ao servidor
  debouncedAtualizarBonus(pericia)
}

// Função para atualizar o treinamento com cálculo imediato do valor
function atualizarTreinamentoPericia(pericia: any) {
  // Pré-cálculo imediato do valor para atualização visual instantânea
  fichaStore.calcularValorPericia(pericia)
  
  // Salva o treinamento no backend
  fichaStore.atualizarTreinamento(pericia)
}

const debouncedAtualizarBonus = debounce((pericia: any) => {
  fichaStore.atualizarBonusAdicional(pericia)
}, 1000)

onMounted(() => {
  // Pega o ID da rota se disponível, senão usa ID fixo como no Angular
  const fichaId = route.params.id ? Number(route.params.id) : 5
  fichaStore.carregarFicha(fichaId)
})
</script>

<style scoped>
/* Estilos para os controles de vida e mana - baseados no PDS WEB */
.custom-bar-red, .custom-bar-blue {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  margin: 10px 0;
  padding: 10px;
  border-radius: 8px;
}

.custom-bar-red {
  background-color: pink;
  border: 2px solid #ff4444;
}

.custom-bar-blue {
  background-color: lightblue;
  border: 2px solid #4488ff;
}

.custom-bar-red button, .custom-bar-blue button {
  background: none;
  border: 1px solid #ccc;
  border-radius: 4px;
  padding: 5px 10px;
  cursor: pointer;
  font-weight: bold;
  transition: all 0.2s;
}

.custom-bar-red button:hover {
  background-color: #ff4444;
  color: white;
  border-color: #ff4444;
}

.custom-bar-blue button:hover {
  background-color: #4488ff;
  color: white;
  border-color: #4488ff;
}

.custom-bar-red input, .custom-bar-blue input {
  width: 60px;
  text-align: center;
  border: 1px solid #ccc;
  border-radius: 4px;
  padding: 5px;
}

.custom-bar-red .mx-2, .custom-bar-blue .mx-2 {
  font-weight: bold;
  font-size: 1.2em;
  margin: 0 5px;
}

/* Input transparente */
.input.is-transparent {
  background-color: transparent;
  border: none;
  box-shadow: none;
  color: black;
}

.input.is-transparent:focus {
  border-bottom: 2px solid #00d1b2;
  outline: none;
}

/* Melhorias na aparência geral */
.level {
  margin-bottom: 1rem !important;
}

.box {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border-radius: 8px;
}

.level-item input {
  border-radius: 4px;
}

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

/* Responsive adjustments */
@media (max-width: 768px) {
  .columns {
    display: block;
  }
  
  .column {
    width: 100% !important;
    margin-bottom: 1rem;
  }
  
  .custom-bar-red, .custom-bar-blue {
    flex-wrap: wrap;
    gap: 3px;
  }
  
  .level {
    flex-direction: column;
    align-items: stretch;
  }
  
  .level-left, .level-right, .level-item {
    justify-content: center;
    margin-bottom: 0.5rem;
  }
}
</style>
