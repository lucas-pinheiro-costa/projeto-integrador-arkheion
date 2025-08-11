<template>
  <Modal 
    :is-open="isOpen" 
    title="Gerenciar Habilidades" 
    size="large" 
    @close="fechar"
  >
    <div class="tabs">
      <ul>
        <li :class="{ 'is-active': activeTab === 'adicionar' }">
          <a @click="activeTab = 'adicionar'">Adicionar Habilidades</a>
        </li>
        <li :class="{ 'is-active': activeTab === 'gerenciar' }">
          <a @click="activeTab = 'gerenciar'">Gerenciar Existentes</a>
        </li>
      </ul>
    </div>
        
        <!-- Tab de Adicionar Habilidades -->
        <div v-if="activeTab === 'adicionar'">
          <div class="field">
            <div class="control">
              <input class="input" type="text" v-model="busca" placeholder="Buscar habilidades..." />
            </div>
          </div>
          
          <!-- Filtros de busca -->
          <div class="field is-grouped is-grouped-multiline">
            <div class="control">
              <div class="select is-small">
                <select v-model="filtros.origem">
                  <option value="">Todas as Origens</option>
                  <option value="rc">Raça</option>
                  <option value="or">Origem</option>
                  <option value="cl">Classe</option>
                  <option value="ge">Geral</option>
                  <option value="de">Destino</option>
                  <option value="to">Tormenta</option>
                  <option value="ou">Outro</option>
                </select>
              </div>
            </div>
            
            <!-- Toggle Homebrew -->
            <div class="control">
              <label class="checkbox">
                <input v-model="filtros.incluirHomebrew" type="checkbox">
                <span class="ml-1">Homebrew</span>
              </label>
            </div>
            
            <!-- Segundo filtro específico que aparece apenas para origens raça, classe ou origem -->
            <div class="control" v-if="['rc', 'or', 'cl'].includes(filtros.origem)">
              <div class="select is-small">
                <select v-model="filtros.especifico">
                  <option value="">Todos</option>
                  <!-- Opções para Raças -->
                  <template v-if="filtros.origem === 'rc'">
                    <option v-for="raca in racasDisponiveis" :key="raca.id" :value="raca.id">
                      {{ raca.nome }}
                    </option>
                  </template>
                  <!-- Opções para Origens -->
                  <template v-if="filtros.origem === 'or'">
                    <option v-for="origem in origensDisponiveis" :key="origem.id" :value="origem.id">
                      {{ origem.nome }}
                    </option>
                  </template>
                  <!-- Opções para Classes -->
                  <template v-if="filtros.origem === 'cl'">
                    <option v-for="classe in classesDisponiveis" :key="classe.id" :value="classe.id">
                      {{ classe.nome }}
                    </option>
                  </template>
                </select>
              </div>
            </div>
          </div>
          
          <div v-if="carregando" class="has-text-centered my-4">
            <span class="icon is-large">
              <i class="fas fa-circle-notch fa-spin"></i>
            </span>
            <p>Carregando...</p>
          </div>
          
          <div v-else-if="!habilidadesDisponiveis || habilidadesDisponiveis.length === 0" class="notification is-info">
            Nenhuma habilidade disponível encontrada.
          </div>
          
          <div v-else class="habilidades-lista">
            <ul>
              <li 
                v-for="habilidade in habilidadesDisponiveisFiltradas" 
                :key="habilidade.id"
                :class="{'habilidade-ja-adicionada': habilidadePertenceAoPersonagem(habilidade)}"
              >
                <HabilidadeItem 
                  :habilidade="habilidade" 
                  :ficha="ficha"
                  :mostrarDescricao="descricoesVisiveis[habilidade.id] || false"
                  :ja-adicionada="habilidadePertenceAoPersonagem(habilidade)"
                  @toggle-descricao="toggleDescricao"
                >
                  <template #botao-esquerda>
                    <button 
                      v-if="!habilidadePertenceAoPersonagem(habilidade)"
                      class="button is-small is-success" 
                      @click="adicionarHabilidade(habilidade)"
                      :title="'Adicionar esta habilidade ao personagem'"
                      :data-habilidade-id="habilidade.id"
                    >
                      <span>Adicionar</span>
                    </button>
                    <button 
                      v-else
                      class="button is-small is-success" 
                      disabled
                      title="Esta habilidade já foi adicionada ao personagem"
                    >
                      <span>Já Adicionada</span>
                    </button>
                  </template>
                </HabilidadeItem>
              </li>
            </ul>
          </div>
        </div>
        
        <!-- Tab de Gerenciar Existentes -->
        <div v-if="activeTab === 'gerenciar'">
          <div class="field">
            <div class="control">
              <input class="input" type="text" v-model="buscaExistentes" placeholder="Filtrar habilidades existentes..." />
            </div>
          </div>
          
          <!-- Filtros de busca para habilidades existentes -->
          <div class="field is-grouped is-grouped-multiline">
            <div class="control">
              <div class="select is-small">
                <select v-model="filtrosExistentes.origem">
                  <option value="">Todas as Habilidades</option>
                  <option value="rc">Raça</option>
                  <option value="or">Origem</option>
                  <option value="cl">Classe</option>
                  <option value="ge">Geral</option>
                  <option value="de">Destino</option>
                  <option value="to">Tormenta</option>
                  <option value="ou">Outro</option>
                </select>
              </div>
            </div>
            
            <!-- Segundo filtro específico que aparece apenas para origens raça, classe ou origem -->
            <div class="control" v-if="['rc', 'or', 'cl'].includes(filtrosExistentes.origem)">
              <div class="select is-small">
                <select v-model="filtrosExistentes.especifico">
                  <option value="">Todos</option>
                  <!-- Opções para Raças -->
                  <template v-if="filtrosExistentes.origem === 'rc'">
                    <option v-for="raca in racasDisponiveis" :key="raca.id" :value="raca.id">
                      {{ raca.nome }}
                    </option>
                  </template>
                  <!-- Opções para Origens -->
                  <template v-if="filtrosExistentes.origem === 'or'">
                    <option v-for="origem in origensDisponiveis" :key="origem.id" :value="origem.id">
                      {{ origem.nome }}
                    </option>
                  </template>
                  <!-- Opções para Classes -->
                  <template v-if="filtrosExistentes.origem === 'cl'">
                    <option v-for="classe in classesDisponiveis" :key="classe.id" :value="classe.id">
                      {{ classe.nome }}
                    </option>
                  </template>
                </select>
              </div>
            </div>
          </div>
          
          <div v-if="!ficha.habilidades || ficha.habilidades.length === 0" class="notification is-warning">
            O personagem não possui habilidades para gerenciar.
          </div>
          
          <div v-else class="habilidades-lista">
            <ul>
              <li v-for="habilidade in habilidadesExistentesFiltradas" :key="habilidade.id">
                <HabilidadeItem 
                  :habilidade="habilidade" 
                  :ficha="ficha"
                  :mostrarDescricao="descricoesVisiveisExistentes[habilidade.id] || false"
                  @toggle-descricao="toggleDescricaoExistente"
                >
                  <template #botao-esquerda>
                    <button class="button is-small is-danger" @click="removerHabilidade(habilidade)">
                      <span>Remover</span>
                    </button>
                  </template>
                </HabilidadeItem>
              </li>
            </ul>
          </div>
        </div>
    <template #footer>
      <button class="button" @click="fechar">Fechar</button>
    </template>
  </Modal>
</template>

<script setup lang="ts">
import Modal from '@/components/shared/Modal.vue';
import type { Ficha, Habilidade } from '@/models';
import { fichaService } from '@/services/api.service';
import { useFichaStore } from '@/stores/ficha.store';
import { computed, onMounted, ref, watch } from 'vue';
import { HabilidadeItem } from './elementos';

const props = defineProps({
  isOpen: {
    type: Boolean,
    default: false
  },
  ficha: {
    type: Object as () => Ficha,
    required: true
  }
});

const emit = defineEmits(['close', 'habilidade-adicionada', 'habilidade-removida']);

// Gerenciamento de estado
const activeTab = ref('adicionar');
const busca = ref('');
const buscaExistentes = ref('');
const habilidadesDisponiveis = ref<Habilidade[]>([]);
const carregando = ref(false);
const fichaStore = useFichaStore();
const descricoesVisiveis = ref<Record<number, boolean>>({});
const descricoesVisiveisExistentes = ref<Record<number, boolean>>({});
const filtros = ref({
  origem: '',
  classe: '',
  raca: '',
  nivel: '',
  especifico: '',
  incluirHomebrew: false
});
const filtrosExistentes = ref({
  origem: '',
  classe: '',
  raca: '',
  nivel: '',
  especifico: '',
  incluirHomebrew: false
});

// Listas para o segundo filtro
const racasDisponiveis = ref<Array<{id: number, nome: string}>>([]);
const origensDisponiveis = ref<Array<{id: number, nome: string}>>([]);
const classesDisponiveis = ref<Array<{id: number, nome: string}>>([]);

// Filtrar habilidades existentes com base na busca e filtros
const habilidadesExistentesFiltradas = computed(() => {
  if (!props.ficha.habilidades) return [];
  
  let habilidadesFiltradas = [...props.ficha.habilidades];
  
  // Aplicar filtro de texto de busca se existir
  if (buscaExistentes.value) {
    const termo = buscaExistentes.value.toLowerCase();
    habilidadesFiltradas = habilidadesFiltradas.filter(h => 
      h.nome?.toLowerCase().includes(termo) || 
      h.descricao?.toLowerCase().includes(termo) ||
      getOrigemText(h)?.toLowerCase().includes(termo)
    );
  }
  
  // Aplicar filtro por origem se selecionado
  if (filtrosExistentes.value.origem) {
    habilidadesFiltradas = habilidadesFiltradas.filter(h => 
      h.origem === filtrosExistentes.value.origem
    );
    
    // Aplicar filtro específico se selecionado
    if (filtrosExistentes.value.especifico && ['rc', 'or', 'cl'].includes(filtrosExistentes.value.origem)) {
      const idEspecifico = parseInt(filtrosExistentes.value.especifico);
      
      if (filtrosExistentes.value.origem === 'rc') {
        // Filtrar por raça específica
        habilidadesFiltradas = habilidadesFiltradas.filter(h => 
          h.raca_pers && h.raca_pers.id === idEspecifico
        );
      } else if (filtrosExistentes.value.origem === 'or') {
        // Filtrar por origem específica
        habilidadesFiltradas = habilidadesFiltradas.filter(h => 
          h.origem_pers && h.origem_pers.id === idEspecifico
        );
      } else if (filtrosExistentes.value.origem === 'cl') {
        // Filtrar por classe específica
        habilidadesFiltradas = habilidadesFiltradas.filter(h => 
          h.classe_pers && h.classe_pers.id === idEspecifico
        );
      }
    }
  }
  
  // Aplicar filtro de homebrew se não estiver incluindo homebrew
  if (!filtrosExistentes.value.incluirHomebrew) {
    habilidadesFiltradas = habilidadesFiltradas.filter(h => !h.homebrew);
  }
  
  return habilidadesFiltradas;
});

// Filtrar habilidades disponíveis com base na busca e filtros
const habilidadesDisponiveisFiltradas = computed(() => {
  if (!habilidadesDisponiveis.value) return [];
  
  let habilidadesFiltradas = [...habilidadesDisponiveis.value];
  
  // Aplicar filtro de texto de busca se existir
  if (busca.value) {
    const termo = busca.value.toLowerCase();
    habilidadesFiltradas = habilidadesFiltradas.filter(h => 
      h.nome?.toLowerCase().includes(termo) || 
      h.descricao?.toLowerCase().includes(termo) ||
      getOrigemText(h)?.toLowerCase().includes(termo)
    );
  }
  
  // Aplicar filtro por origem se selecionado
  if (filtros.value.origem) {
    habilidadesFiltradas = habilidadesFiltradas.filter(h => 
      h.origem === filtros.value.origem
    );
    
    // Aplicar filtro específico se selecionado
    if (filtros.value.especifico && ['rc', 'or', 'cl'].includes(filtros.value.origem)) {
      const idEspecifico = parseInt(filtros.value.especifico);
      
      if (filtros.value.origem === 'rc') {
        // Filtrar por raça específica
        habilidadesFiltradas = habilidadesFiltradas.filter(h => 
          h.raca_pers && h.raca_pers.id === idEspecifico
        );
      } else if (filtros.value.origem === 'or') {
        // Filtrar por origem específica
        habilidadesFiltradas = habilidadesFiltradas.filter(h => 
          h.origem_pers && h.origem_pers.id === idEspecifico
        );
      } else if (filtros.value.origem === 'cl') {
        // Filtrar por classe específica
        habilidadesFiltradas = habilidadesFiltradas.filter(h => 
          h.classe_pers && h.classe_pers.id === idEspecifico
        );
      }
    }
  }

  // Aplicar filtro de homebrew
  if (!filtros.value.incluirHomebrew) {
    habilidadesFiltradas = habilidadesFiltradas.filter(h => !h.homebrew);
  }
  
  return habilidadesFiltradas;
});

// Função auxiliar para obter o texto da origem da habilidade
function getOrigemText(habilidade: Habilidade | any): string {
  // Mapeamento das origens para texto legível
  const origens: Record<string, string> = {
    'rc': 'Raça',
    'or': 'Origem',
    'cl': 'Classe',
    'ge': 'Geral',
    'de': 'Destino',
    'to': 'Tormenta',
    'ou': 'Outro'
  };
  
  const origemBasica = origens[habilidade.origem] || '';
  
  // Adicionar detalhes específicos com base no tipo de origem
  if (habilidade.origem === 'rc' && habilidade.raca_pers) {
    return `${origemBasica}: ${habilidade.raca_pers.nome}`;
  } else if (habilidade.origem === 'or' && habilidade.origem_pers) {
    return `${origemBasica}: ${habilidade.origem_pers.nome}`;
  } else if (habilidade.origem === 'cl' && habilidade.classe_pers) {
    return `${origemBasica}: ${habilidade.classe_pers.nome}`;
  }
  
  return origemBasica;
}

// Verifica se a habilidade já pertence ao personagem
function habilidadePertenceAoPersonagem(habilidade: Habilidade): boolean {
  if (!props.ficha.habilidades || !props.ficha.habilidades.length) return false;
  
  return props.ficha.habilidades.some(h => h.id === habilidade.id);
}

// Métodos
async function buscarHabilidades() {
  if (!props.ficha.id) return;
  
  carregando.value = true;
  
  try {
    // Usamos o parâmetro incluirTodasHabilidades para obter todas as habilidades de uma vez
    const resultado = await fichaService.buscarHabilidadesDisponiveis(
      props.ficha.id, 
      "", 
      { incluirTodasHabilidades: true }
    );
    
    habilidadesDisponiveis.value = resultado;
    console.log(`Encontradas ${habilidadesDisponiveis.value.length} habilidades.`);
  } catch (error) {
    console.error('Erro ao buscar habilidades:', error);
    alert(`Falha ao buscar habilidades disponíveis: ${(error as Error).message}`);
    habilidadesDisponiveis.value = [];
  } finally {
    carregando.value = false;
  }
}

async function adicionarHabilidade(habilidade: Habilidade | any) {
  if (!props.ficha.id) return;
  
  // Verificar se a habilidade já pertence ao personagem
  if (habilidadePertenceAoPersonagem(habilidade)) {
    alert('Esta habilidade já foi adicionada ao personagem.');
    return;
  }
  
  // Referência ao elemento do botão para animação
  const botaoElement = document.querySelector(`[data-habilidade-id="${habilidade.id}"]`) as HTMLElement;
  if (botaoElement) {
    botaoElement.classList.add('is-loading');
  }
  
  try {
    await fichaService.adicionarHabilidade(props.ficha.id, habilidade.id);
    
    // Recarregar a ficha para obter os dados atualizados
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Notificar o componente pai
    emit('habilidade-adicionada', habilidade.id);
    
    // Feedback visual de sucesso
    if (botaoElement) {
      botaoElement.classList.remove('is-loading');
      botaoElement.classList.add('is-success');
      botaoElement.classList.add('pulse-success');
      setTimeout(() => {
        botaoElement.classList.remove('pulse-success');
      }, 1000);
    }
  } catch (error) {
    console.error('Erro ao adicionar habilidade:', error);
    alert('Erro ao adicionar habilidade: ' + (error as Error).message);
    
    // Remover indicador de loading em caso de erro
    if (botaoElement) {
      botaoElement.classList.remove('is-loading');
    }
  }
}

async function removerHabilidade(habilidade: Habilidade | any) {
  if (!props.ficha.id) return;
  
  try {
    await fichaService.removerHabilidade(props.ficha.id, habilidade.id);
    
    // Recarregar a ficha para obter os dados atualizados
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Notificar o componente pai
    emit('habilidade-removida', habilidade.id);
  } catch (error) {
    console.error('Erro ao remover habilidade:', error);
    alert('Erro ao remover habilidade: ' + (error as Error).message);
  }
}

function toggleDescricao(habilidadeId: number) {
  // Cria uma cópia do objeto para garantir reatividade
  const novoEstado = { ...descricoesVisiveis.value };
  novoEstado[habilidadeId] = !descricoesVisiveis.value[habilidadeId];
  descricoesVisiveis.value = novoEstado;
}

function toggleDescricaoExistente(habilidadeId: number) {
  // Cria uma cópia do objeto para garantir reatividade
  const novoEstado = { ...descricoesVisiveisExistentes.value };
  novoEstado[habilidadeId] = !descricoesVisiveisExistentes.value[habilidadeId];
  descricoesVisiveisExistentes.value = novoEstado;
}



function fechar() {
  emit('close');
}

// Recarregar dados quando o modal for aberto
watch(() => props.isOpen, (novoValor) => {
  if (novoValor) {
    // Limpar busca e filtros ao abrir o modal
    busca.value = '';
    buscaExistentes.value = '';
    filtros.value = {
      origem: '',
      classe: '',
      raca: '',
      nivel: '',
      especifico: '',
      incluirHomebrew: false
    };
    filtrosExistentes.value = {
      origem: '',
      classe: '',
      raca: '',
      nivel: '',
      especifico: '',
      incluirHomebrew: false
    };
    // Definir guia padrão
    activeTab.value = 'adicionar';
    // Buscar habilidades disponíveis
    buscarHabilidades();
  } else {
    // Limpar estados quando o modal for fechado
    descricoesVisiveis.value = {};
    descricoesVisiveisExistentes.value = {};
  }
});

// Resetar filtros e busca ao trocar de aba
watch(() => activeTab.value, (novaAba) => {
  if (novaAba === 'adicionar') {
    busca.value = '';
    filtros.value = {
      origem: '',
      classe: '',
      raca: '',
      nivel: '',
      especifico: '',
      incluirHomebrew: false
    };
  } else {
    buscaExistentes.value = '';
    filtrosExistentes.value = {
      origem: '',
      classe: '',
      raca: '',
      nivel: '',
      especifico: '',
      incluirHomebrew: false
    };
  }
});

// Função para extrair listas de raças, origens e classes das habilidades
function extrairListasDeHabilidades() {
  if (!habilidadesDisponiveis.value || habilidadesDisponiveis.value.length === 0) return;
  
  // Extrair raças únicas das habilidades
  const racas = new Map();
  // Extrair origens únicas das habilidades
  const origens = new Map();
  // Extrair classes únicas das habilidades
  const classes = new Map();
  
  habilidadesDisponiveis.value.forEach(h => {
    // Adicionar raça se existir e ainda não estiver na lista
    if (h.origem === 'rc' && h.raca_pers && h.raca_pers.id) {
      racas.set(h.raca_pers.id, { id: h.raca_pers.id, nome: h.raca_pers.nome });
    }
    
    // Adicionar origem se existir e ainda não estiver na lista
    if (h.origem === 'or' && h.origem_pers && h.origem_pers.id) {
      origens.set(h.origem_pers.id, { id: h.origem_pers.id, nome: h.origem_pers.nome });
    }
    
    // Adicionar classe se existir e ainda não estiver na lista
    if (h.origem === 'cl' && h.classe_pers && h.classe_pers.id) {
      classes.set(h.classe_pers.id, { id: h.classe_pers.id, nome: h.classe_pers.nome });
    }
  });
  
  // Converter os Maps para arrays
  racasDisponiveis.value = Array.from(racas.values());
  origensDisponiveis.value = Array.from(origens.values());
  classesDisponiveis.value = Array.from(classes.values());
  
  console.log(`Encontradas ${racasDisponiveis.value.length} raças, ${origensDisponiveis.value.length} origens e ${classesDisponiveis.value.length} classes únicas nas habilidades.`);
}

// Resetar filtro específico quando o tipo de origem mudar
watch(() => filtros.value.origem, (novoValor) => {
  filtros.value.especifico = '';
});

// Resetar filtro específico existente quando o tipo de origem mudar
watch(() => filtrosExistentes.value.origem, (novoValor) => {
  filtrosExistentes.value.especifico = '';
});

// Carregar dados iniciais quando o componente for montado
onMounted(() => {
  if (props.isOpen) {
    buscarHabilidades();
  }
});

// Atualizar listas para o segundo filtro quando as habilidades forem carregadas
watch(() => habilidadesDisponiveis.value, (novoValor) => {
  if (novoValor && novoValor.length > 0) {
    extrairListasDeHabilidades();
  }
});

// Não precisamos de um watcher para busca e filtros na aba de adicionar 
// porque estamos usando um computed property (habilidadesDisponiveisFiltradas)
// que responde automaticamente às mudanças dessas variáveis reativas
</script>

<style scoped>
.habilidades-lista {
  max-height: 400px;
  overflow-y: auto;
  padding: 0.5rem 0;
}

ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

li {
  margin-bottom: 0.5rem;
}

/* Estilo para botões desabilitados */
.button.is-disabled {
  opacity: 0.7;
  cursor: not-allowed;
  background-color: #dbdbdb;
  border-color: #b5b5b5;
  color: #7a7a7a;
}

/* Estilo para habilidades já adicionadas */
.habilidade-ja-adicionada .box {
  background-color: rgba(220, 220, 220, 0.3);
  border-left: 4px solid #48c774;
  position: relative;
}

/* Remova a tag de "Já adicionada" como pseudo-elemento */
/* Vamos usar uma classe personalizada que será adicionada ao componente */

/* Destaque para origens das habilidades */
.origem-badge {
  display: inline-block;
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 0.8rem;
  font-weight: bold;
  margin-left: 8px;
  background-color: #f5f5f5;
  color: #4a4a4a;
}

.origem-raca { background-color: #ffedd8; color: #96591b; }
.origem-classe { background-color: #e3f2fd; color: #0d47a1; }
.origem-origem { background-color: #e8f5e9; color: #1b5e20; }
.origem-geral { background-color: #f5f5f5; color: #424242; }
.origem-destino { background-color: #f3e5f5; color: #6a1b9a; }
.origem-tormenta { background-color: #ffebee; color: #b71c1c; }

/* Animação de pulso para feedback visual */
@keyframes pulse-success {
  0% {
    box-shadow: 0 0 0 0 rgba(72, 199, 116, 0.7);
  }
  70% {
    box-shadow: 0 0 0 10px rgba(72, 199, 116, 0);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(72, 199, 116, 0);
  }
}

.pulse-success {
  animation: pulse-success 0.8s 1;
}
</style>
