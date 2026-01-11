<template>
  <div class="box">
    <!-- Barra de Navegação das Abas -->
    <nav class="navbar mb-4">
      <a 
        class="button" 
        :class="{ 'is-active': activeTab === 'combate' }" 
        @click="selecionarAba('combate')"
      >
        Combate
      </a>
      <a 
        class="button ml-2" 
        :class="{ 'is-active': activeTab === 'habilidades' }" 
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
            <span>Buscar</span>
          </button>
        </div>
      </div>
      
      <!-- Filtros Avançados para Ataques -->
      <div class="columns mt-3">
        <div class="column">
          <div class="field">
            <label class="label is-small">Raça</label>
            <div class="control">
              <div class="select is-small is-fullwidth">
                <select v-model="filtroRacaAtaque">
                  <option value="">Todas</option>
                  <option v-for="raca in racasDisponiveis" :key="raca.id" :value="raca.id">
                    {{ raca.nome }}
                  </option>
                </select>
              </div>
            </div>
          </div>
        </div>
        <div class="column">
          <div class="field">
            <label class="label is-small">Origem</label>
            <div class="control">
              <div class="select is-small is-fullwidth">
                <select v-model="filtroOrigemAtaque">
                  <option value="">Todas</option>
                  <option v-for="origem in origensDisponiveis" :key="origem.id" :value="origem.id">
                    {{ origem.nome }}
                  </option>
                </select>
              </div>
            </div>
          </div>
        </div>
        <div class="column">
          <div class="field">
            <label class="label is-small">Classe</label>
            <div class="control">
              <div class="select is-small is-fullwidth">
                <select v-model="filtroClasseAtaque">
                  <option value="">Todas</option>
                  <option v-for="classe in classesDisponiveis" :key="classe.id" :value="classe.id">
                    {{ classe.nome }}
                  </option>
                </select>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- Toggle Homebrew para Ataques -->
      <div class="field">
        <div class="control">
          <label class="checkbox">
            <input v-model="incluirHomebrewAtaques" type="checkbox">
            <span class="ml-2">Incluir ataques Homebrew</span>
          </label>
        </div>
      </div>

      <div class="is-flex is-justify-content-flex-end">
        <div class="buttons">
          <button @click="abrirModalAtaques" class="button is-dark is-small" style="margin-top: 20px;">
            Gerenciar Ataques
          </button>
        </div>
      </div>
      
      <!-- Modal de gerenciamento de ataques -->
      <AtaquesModal 
        :is-open="modalAtaquesAberto" 
        :ficha="props.ficha" 
        @close="fecharModalAtaques"
        @ataque-adicionado="onAtaqueAdicionado"
        @ataque-removido="onAtaqueRemovido"
      />

      <h3 class="title is-5">Ataques</h3>
      <div v-if="props.ficha.ataques && props.ficha.ataques.length > 0">
        <ul>
          <li v-for="ataque in ataquesFilterados" :key="ataque.id">
            <AtaqueItem 
              :ataque="ataque" 
              :mostrarDescricao="descricoesVisiveis[ataque.id]"
              @toggle-descricao="toggleDescricaoAtaque"
              @excluir="excluirAtaque"
            />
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
            <span>Buscar</span>
          </button>
        </div>
      </div>

      <!-- Filtros Avançados para Habilidades -->
      <div class="columns mt-3">
        <div class="column">
          <div class="field">
            <label class="label is-small">Raça</label>
            <div class="control">
              <div class="select is-small is-fullwidth">
                <select v-model="filtroRacaHabilidade">
                  <option value="">Todas</option>
                  <option v-for="raca in racasDisponiveis" :key="raca.id" :value="raca.id">
                    {{ raca.nome }}
                  </option>
                </select>
              </div>
            </div>
          </div>
        </div>
        <div class="column">
          <div class="field">
            <label class="label is-small">Origem</label>
            <div class="control">
              <div class="select is-small is-fullwidth">
                <select v-model="filtroOrigemHabilidade">
                  <option value="">Todas</option>
                  <option v-for="origem in origensDisponiveis" :key="origem.id" :value="origem.id">
                    {{ origem.nome }}
                  </option>
                </select>
              </div>
            </div>
          </div>
        </div>
        <div class="column">
          <div class="field">
            <label class="label is-small">Classe</label>
            <div class="control">
              <div class="select is-small is-fullwidth">
                <select v-model="filtroClasseHabilidade">
                  <option value="">Todas</option>
                  <option v-for="classe in classesDisponiveis" :key="classe.id" :value="classe.id">
                    {{ classe.nome }}
                  </option>
                </select>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Toggle Homebrew para Habilidades -->
      <div class="field">
        <div class="control">
          <label class="checkbox">
            <input v-model="incluirHomebrewHabilidades" type="checkbox">
            <span class="ml-2">Incluir habilidades Homebrew</span>
          </label>
        </div>
      </div>

      <div class="is-flex is-justify-content-flex-end">
        <div class="buttons">
          <button @click="abrirModalHabilidades" class="button is-dark is-small" style="margin-top: 20px;">
            Gerenciar Habilidades
          </button>
        </div>
      </div>
      
      <!-- Modal de gerenciamento de habilidades -->
      <HabilidadesModal 
        :is-open="modalHabilidadesAberto" 
        :ficha="props.ficha" 
        @close="fecharModalHabilidades"
        @habilidade-adicionada="onHabilidadeAdicionada"
        @habilidade-removida="onHabilidadeRemovida"
      />

      <h3 class="title is-5">Habilidades</h3>
      <div v-if="props.ficha.habilidades && props.ficha.habilidades.length > 0">
        <ul>
          <li v-for="habilidade in habilidadesFilteradas" :key="habilidade.id">
            <HabilidadeItem 
              :habilidade="habilidade" 
              :mostrarDescricao="descricoesVisiveisHabilidades[habilidade.id]"
              :ficha="props.ficha"
              :showActionButton="false"
              @toggle-descricao="toggleDescricaoHabilidade"
            >
              <template #botao-esquerda>
                <button class="button is-small is-danger" @click="removerHabilidadeRapido(habilidade)">
                  <span>Excluir</span>
                </button>
              </template>
            </HabilidadeItem>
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
import { fichaService } from '@/services/api.service'
import { useFichaStore } from '@/stores/ficha.store'
import { computed, ref, watch } from 'vue'
import { AtaqueItem, HabilidadeItem } from './elementos'
import { HabilidadesModal, AtaquesModal } from './index'

import type { Ficha } from '@/models'

const props = defineProps({
  ficha: {
    type: Object as () => Ficha,
    required: true
  },
  activeTab: {
    type: String,
    default: 'combate'
  }
})

const emit = defineEmits(['selecionarAba', 'atualizarFicha'])

// Estado para modais
const modalHabilidadesAberto = ref(false)
const modalAtaquesAberto = ref(false)
const fichaStore = useFichaStore()

const filtroAtaque = ref('')
const filtroHabilidade = ref('')
const filtroRacaAtaque = ref('')
const filtroOrigemAtaque = ref('')
const filtroClasseAtaque = ref('')
const filtroRacaHabilidade = ref('')
const filtroOrigemHabilidade = ref('')
const filtroClasseHabilidade = ref('')
const incluirHomebrewAtaques = ref(false)
const incluirHomebrewHabilidades = ref(false)
const descricoesVisiveis = ref<{[key: number]: boolean}>({})
const descricoesVisiveisHabilidades = ref<{[key: number]: boolean}>({})

// Computed para raças, origens e classes disponíveis
const racasDisponiveis = computed(() => {
  if (!props.ficha?.racas) return []
  return props.ficha.racas
})

const origensDisponiveis = computed(() => {
  if (!props.ficha?.origens) return []
  return props.ficha.origens
})

const classesDisponiveis = computed(() => {
  if (!props.ficha?.niveisClasse) return []
  return props.ficha.niveisClasse.map((nc: any) => nc.classe).filter((c: any) => c)
})

// Estados para armazenar resultados de filtragem do servidor (para uso futuro)
const ataquesFiltradosServidor = ref<any[]>([])
const habilidadesFiltradosServidor = ref<any[]>([])

// Watchers para realizar buscas no servidor (para uso futuro)
watch([filtroAtaque, incluirHomebrewAtaques], async () => {
  if (props.ficha?.id) {
    try {
      // Comentado por enquanto para manter a filtragem no cliente
      // const resultado = await fichaService.buscarAtaquesFiltrados(props.ficha.id, {
      //   nome: filtroAtaque.value,
      //   incluirHomebrew: incluirHomebrewAtaques.value
      // });
      // ataquesFiltradosServidor.value = resultado;
    } catch (error) {
      console.error('Erro ao buscar ataques filtrados:', error);
    }
  }
});

watch([filtroHabilidade, incluirHomebrewHabilidades], async () => {
  if (props.ficha?.id) {
    try {
      // Comentado por enquanto para manter a filtragem no cliente
      // const resultado = await fichaService.buscarHabilidadesFiltradas(props.ficha.id, {
      //   nome: filtroHabilidade.value,
      //   incluirHomebrew: incluirHomebrewHabilidades.value
      // });
      // habilidadesFiltradosServidor.value = resultado;
    } catch (error) {
      console.error('Erro ao buscar habilidades filtradas:', error);
    }
  }
});

const ataquesFilterados = computed(() => {
  if (!props.ficha.ataques) return []
  
  let ataquesFiltrados = props.ficha.ataques
  
  // Filtrar por homebrew
  if (!incluirHomebrewAtaques.value) {
    ataquesFiltrados = ataquesFiltrados.filter((ataque: any) => !ataque.homebrew)
  }
  
  // Filtrar por nome
  if (filtroAtaque.value) {
    ataquesFiltrados = ataquesFiltrados.filter((ataque: any) => 
      ataque.nome.toLowerCase().includes(filtroAtaque.value.toLowerCase())
    )
  }
  
  // Filtrar por raça
  if (filtroRacaAtaque.value) {
    ataquesFiltrados = ataquesFiltrados.filter((ataque: any) => 
      ataque.raca_id === Number(filtroRacaAtaque.value)
    )
  }
  
  // Filtrar por origem
  if (filtroOrigemAtaque.value) {
    ataquesFiltrados = ataquesFiltrados.filter((ataque: any) => 
      ataque.origem_id === Number(filtroOrigemAtaque.value)
    )
  }
  
  // Filtrar por classe
  if (filtroClasseAtaque.value) {
    ataquesFiltrados = ataquesFiltrados.filter((ataque: any) => 
      ataque.classe_id === Number(filtroClasseAtaque.value)
    )
  }
  
  return ataquesFiltrados
})

const habilidadesFilteradas = computed(() => {
  if (!props.ficha.habilidades) return []
  
  let habilidadesFiltradas = props.ficha.habilidades
  
  // Filtrar por homebrew
  if (!incluirHomebrewHabilidades.value) {
    habilidadesFiltradas = habilidadesFiltradas.filter((habilidade: any) => !habilidade.homebrew)
  }
  
  // Filtrar por nome
  if (filtroHabilidade.value) {
    habilidadesFiltradas = habilidadesFiltradas.filter((habilidade: any) => 
      habilidade.nome.toLowerCase().includes(filtroHabilidade.value.toLowerCase())
    )
  }
  
  // Filtrar por raça
  if (filtroRacaHabilidade.value) {
    habilidadesFiltradas = habilidadesFiltradas.filter((habilidade: any) => 
      habilidade.raca_id === Number(filtroRacaHabilidade.value) ||
      habilidade.raca_pers?.id === Number(filtroRacaHabilidade.value)
    )
  }
  
  // Filtrar por origem
  if (filtroOrigemHabilidade.value) {
    habilidadesFiltradas = habilidadesFiltradas.filter((habilidade: any) => 
      habilidade.origem_id === Number(filtroOrigemHabilidade.value) ||
      habilidade.origem_pers?.id === Number(filtroOrigemHabilidade.value)
    )
  }
  
  // Filtrar por classe
  if (filtroClasseHabilidade.value) {
    habilidadesFiltradas = habilidadesFiltradas.filter((habilidade: any) => 
      habilidade.classe_id === Number(filtroClasseHabilidade.value) ||
      habilidade.classe_pers?.id === Number(filtroClasseHabilidade.value)
    )
  }
  
  return habilidadesFiltradas
})

function selecionarAba(aba: string) {
  emit('selecionarAba', aba)
}

function toggleDescricaoAtaque(ataqueId: number) {
  descricoesVisiveis.value[ataqueId] = !descricoesVisiveis.value[ataqueId]
}

function toggleDescricaoHabilidade(habilidadeId: number) {
  descricoesVisiveisHabilidades.value[habilidadeId] = !descricoesVisiveisHabilidades.value[habilidadeId]
}

// Função auxiliar para exibir a origem da habilidade
function getOrigemDisplay(origem: string): string {
  // Baseado nas opções do modelo Habilidade.ORIGEM no backend
  const origens: Record<string, string> = {
    'rc': 'Raça',
    'or': 'Origem',
    'cl': 'Classe',
    'ge': 'Geral',
    'de': 'Destino',
    'to': 'Tormenta',
    'ou': 'Outro'
  };
  
  return origens[origem] || origem || 'Desconhecido';
}

// Função auxiliar para exibir a origem completa da habilidade
function getOrigemDisplayCompleta(habilidade: any): string {
  // Verifica se existem objetos de origem diretos
  if (habilidade.raca_pers && habilidade.raca_pers.nome) {
    return habilidade.raca_pers.nome;
  } else if (habilidade.origem_pers && habilidade.origem_pers.nome) {
    return habilidade.origem_pers.nome;
  } else if (habilidade.classe_pers && habilidade.classe_pers.nome) {
    return `${habilidade.classe_pers.nome} ${habilidade.nivel_habilidade || ''}`.trim();
  } 
  
  // Se não tem objeto direto, tenta usar o campo origem para mostrar o tipo genérico
  else if (habilidade.origem) {
    const tipoOrigem = getOrigemDisplay(habilidade.origem);
    
    // Se a habilidade tem o campo classe_id, tenta encontrar o nome da classe
    if (habilidade.classe_id && props.ficha?.niveisClasse) {
      // Procura nos níveis de classe da ficha para obter o nome
      const classeEncontrada = props.ficha.niveisClasse.find((nc: any) => 
        nc.classe?.id === habilidade.classe_id
      );
      
      if (classeEncontrada && classeEncontrada.classe?.nome) {
        return `${classeEncontrada.classe.nome} ${habilidade.nivel_habilidade || ''}`.trim();
      }
    }
    
    return tipoOrigem;
  } 
  
  // Último caso, apenas retorna "Desconhecido"
  else {
    return "Desconhecido";
  }
}

// Funções para gerenciar o modal de habilidades
function abrirModalHabilidades() {
  modalHabilidadesAberto.value = true
}

function fecharModalHabilidades() {
  modalHabilidadesAberto.value = false
}

// Funções para gerenciar o modal de ataques
function abrirModalAtaques() {
  modalAtaquesAberto.value = true
}

function fecharModalAtaques() {
  modalAtaquesAberto.value = false
}

// Função para remover habilidade rapidamente (sem abrir modal)
async function removerHabilidadeRapido(habilidade: any) {
  if (!props.ficha?.id) return
  
  try {
    await fichaService.removerHabilidade(props.ficha.id, habilidade.id)
    
    // Recarregar a ficha para obter a lista atualizada
    await fichaStore.carregarFicha(props.ficha.id)
    
    // Notificar o componente pai para atualizar
    emit('atualizarFicha')
    
  } catch (error: any) {
    console.error('Erro ao remover habilidade:', error)
    alert('Erro ao remover habilidade: ' + (error.message || 'Erro desconhecido'))
  }
}

// Callbacks de eventos do modal de habilidades
async function onHabilidadeAdicionada(habilidadeId: number) {
  // Esta função será chamada quando uma habilidade for adicionada no modal
  // A ficha já será recarregada pelo modal, mas podemos notificar o pai se necessário
  emit('atualizarFicha')
}

async function onHabilidadeRemovida(habilidadeId: number) {
  // Esta função será chamada quando uma habilidade for removida no modal
  // A ficha já será recarregada pelo modal, mas podemos notificar o pai se necessário
  emit('atualizarFicha')
}

// Callbacks de eventos do modal de ataques
async function onAtaqueAdicionado(ataqueId: number) {
  await fichaStore.carregarFicha(props.ficha.id)
  emit('atualizarFicha')
}

async function onAtaqueRemovido(ataqueId: number) {
  await fichaStore.carregarFicha(props.ficha.id)
  emit('atualizarFicha')
}

// Função para excluir um ataque da ficha
async function excluirAtaque(ataque: any) {
  if (!props.ficha?.id || !ataque?.id) return
  
  try {
    // Chamar o serviço para remover o ataque
    await fichaService.removerAtaque(props.ficha.id, ataque.id)
    
    // Recarregar a ficha para obter a lista atualizada
    await fichaStore.carregarFicha(props.ficha.id)
    
    // Notificar o componente pai para atualizar
    emit('atualizarFicha')
    
  } catch (error: any) {
    console.error('Erro ao remover ataque:', error)
    alert('Erro ao remover ataque: ' + (error.message || 'Erro desconhecido'))
  }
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

/* Estilos para habilidades */
.habilidade-cabecalho {
  display: flex;
  justify-content: flex-start;
  align-items: center;
  margin-bottom: 0.75rem;
  gap: 1rem;
}

.habilidade-titulo {
  display: flex;
  align-items: center;
  flex: 1;
}

.habilidade-titulo .title {
  margin-bottom: 0 !important;
  margin-right: 0.5rem;
}

.habilidade-origem {
  font-size: 0.95rem;
  color: #666;
}
</style>
