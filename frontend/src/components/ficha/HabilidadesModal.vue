<template>
  <Modal :is-open="isOpen" title="Adicionar Habilidades" @close="fecharModal" size="large">
    <div class="habilidades-modal">
      <!-- Campo de busca para todas as abas -->
      <div class="field mb-4">
        <div class="control has-icons-left">
          <input class="input" type="text" placeholder="Buscar habilidades..." v-model="buscarHabilidadesDisponiveis">
          <span class="icon is-left">
            <i class="fas fa-search"></i>
          </span>
        </div>
      </div>
      
      <!-- Navegação por abas de categorias -->
      <div class="tabs is-boxed mb-2">
        <ul>
          <li :class="{'is-active': activeTab === 'todas'}">
            <a @click="selecionarAba('todas')">Todas</a>
          </li>
          <li :class="{'is-active': activeTab === 'origens'}">
            <a @click="selecionarAba('origens')">Origens</a>
          </li>
          <li :class="{'is-active': activeTab === 'racas'}">
            <a @click="selecionarAba('racas')">Raças</a>
          </li>
          <li :class="{'is-active': activeTab === 'classes'}">
            <a @click="selecionarAba('classes')">Classes</a>
          </li>
          <li :class="{'is-active': activeTab === 'gerais'}">
            <a @click="selecionarAba('gerais')">Gerais</a>
          </li>
          <li :class="{'is-active': activeTab === 'destinos'}">
            <a @click="selecionarAba('destinos')">Destinos</a>
          </li>
          <li :class="{'is-active': activeTab === 'tormentas'}">
            <a @click="selecionarAba('tormentas')">Tormentas</a>
          </li>
          <li :class="{'is-active': activeTab === 'outros'}">
            <a @click="selecionarAba('outros')">Outros</a>
          </li>
        </ul>
      </div>
      
      <!-- Filtros específicos baseados na aba -->
      <div class="filtros-container" v-if="['origens', 'racas', 'classes'].includes(activeTab)">
        <!-- Aba: Origens -->
        <div v-if="activeTab === 'origens'" class="field">
          <label class="label is-small">Selecione o tipo de origem</label>
          <div v-if="carregandoDadosFiltro" class="has-text-centered my-2">
            <span class="icon is-small">
              <i class="fas fa-circle-notch fa-spin"></i>
            </span>
            <small>Carregando origens...</small>
          </div>
          <div class="control" v-else>
            <div class="select is-fullwidth" :class="{'is-loading': carregandoDadosFiltro}">
              <select v-model="filtros.origem" @change="aplicarFiltros">
                <option :value="null">Todas as origens</option>
                <option v-for="origem in origensDisponiveis" :key="origem.id" :value="origem.id">
                  {{ origem.nome }}
                </option>
              </select>
            </div>
            <p v-if="origensDisponiveis.length === 0" class="help is-info mt-2">
              Usando dados mockados devido a problemas no servidor.
            </p>
          </div>
        </div>
        
        <!-- Aba: Raças -->
        <div v-if="activeTab === 'racas'" class="field">
          <label class="label is-small">Selecione a raça</label>
          <div v-if="carregandoDadosFiltro" class="has-text-centered my-2">
            <span class="icon is-small">
              <i class="fas fa-circle-notch fa-spin"></i>
            </span>
            <small>Carregando raças...</small>
          </div>
          <div class="control" v-else>
            <div class="select is-fullwidth">
              <select v-model="filtros.raca" @change="aplicarFiltros">
                <option :value="null">Todas as raças</option>
                <option v-for="raca in racasDisponiveis" :key="raca.id" :value="raca.id">
                  {{ raca.nome }}
                </option>
              </select>
            </div>
            <p v-if="racasDisponiveis.length === 0" class="help is-info mt-2">
              Usando dados mockados devido a problemas no servidor.
            </p>
          </div>
        </div>
        
        <!-- Aba: Classes -->
        <div v-if="activeTab === 'classes'">
          <div class="field">
            <label class="label is-small">Selecione a classe</label>
            <div v-if="carregandoDadosFiltro" class="has-text-centered my-2">
              <span class="icon is-small">
                <i class="fas fa-circle-notch fa-spin"></i>
              </span>
              <small>Carregando classes...</small>
            </div>
            <div class="control" v-else>
              <div class="select is-fullwidth">
                <select v-model="filtros.classe" @change="aplicarFiltros">
                  <option :value="null">Todas as classes</option>
                  <option v-for="classe in classesDisponiveis" :key="classe.id" :value="classe.id">
                    {{ classe.nome }}
                  </option>
                </select>
              </div>
              <p v-if="classesDisponiveis.length === 0" class="help is-info mt-2">
                Usando dados mockados devido a problemas no servidor.
              </p>
            </div>
          </div>
          
          <div class="field mt-3">
            <label class="label is-small">Nível da habilidade</label>
            <div class="control">
              <div class="select is-fullwidth">
                <select v-model="filtros.nivel" @change="aplicarFiltros">
                  <option :value="null">Todos os níveis</option>
                  <option v-for="n in 20" :key="n" :value="n">{{ n }}</option>
                </select>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Botão de limpar filtros (apenas para abas com filtros) -->
        <div class="field is-grouped mt-4 mb-4">
          <div class="control">
            <button class="button is-light" @click="limparFiltros">
              Limpar Filtros
            </button>
          </div>
        </div>
      </div>
      
      <!-- Descrições para abas simples -->
      <div v-if="activeTab === 'todas'" class="notification is-light mb-4">
        <p class="has-text-weight-medium">Todas as Habilidades</p>
        <p class="is-size-7">Mostrando todas as habilidades disponíveis. Use os filtros nas outras abas para refinar sua busca.</p>
      </div>
      
      <div v-if="activeTab === 'gerais'" class="notification is-light mb-4">
        <p class="has-text-weight-medium">Habilidades Gerais</p>
        <p class="is-size-7">Habilidades que podem ser adquiridas por qualquer personagem, independente de raça, origem ou classe.</p>
      </div>
      
      <div v-if="activeTab === 'destinos'" class="notification is-light mb-4">
        <p class="has-text-weight-medium">Habilidades de Destino</p>
        <p class="is-size-7">Habilidades relacionadas aos destinos dos personagens.</p>
      </div>
      
      <div v-if="activeTab === 'tormentas'" class="notification is-light mb-4">
        <p class="has-text-weight-medium">Habilidades de Tormenta</p>
        <p class="is-size-7">Habilidades relacionadas à Tormenta.</p>
      </div>
      
      <div v-if="activeTab === 'outros'" class="notification is-light mb-4">
        <p class="has-text-weight-medium">Outras Habilidades</p>
        <p class="is-size-7">Habilidades que não se encaixam nas outras categorias.</p>
      </div>
      
      <!-- Loading indicator -->
      <div v-if="carregandoHabilidades" class="has-text-centered my-4">
        <span class="icon is-large">
          <i class="fas fa-circle-notch fa-spin fa-2x"></i>
        </span>
        <p>Carregando habilidades...</p>
      </div>
      
      <!-- Lista de habilidades disponíveis -->
      <div v-else-if="habilidadesDisponiveis.length > 0" class="habilidades-lista">
        <div v-for="habilidade in habilidadesDisponiveis" :key="habilidade.id">
          <HabilidadeItem
            :habilidade="habilidade"
            :mostrarDescricao="descricoesVisiveisHabilidades[habilidade.id]"
            :possuiHabilidade="possuiHabilidade(habilidade.id)"
            :isLoading="adicionandoHabilidade === habilidade.id"
            :ficha="props.ficha"
            @toggle-descricao="toggleDescricaoHabilidade"
            @adicionar="adicionarHabilidade"
          >
            <!-- Não precisamos de botão à esquerda no modal -->
          </HabilidadeItem>
        </div>
      </div>
      <p v-else class="has-text-centered mt-4">
        Nenhuma habilidade encontrada.
        <span v-if="buscarHabilidadesDisponiveis || filtrosAplicados">Tente outros filtros ou termos para busca.</span>
      </p>
      
      <!-- Modal de confirmação para remover habilidade -->
      <div class="modal" :class="{'is-active': habilidadeParaRemover !== null}">
        <div class="modal-background" @click="cancelarRemocao"></div>
        <div class="modal-content">
          <div class="box">
            <h4 class="title is-5">Confirmar Remoção</h4>
            <p>Tem certeza que deseja remover a habilidade <strong>{{ habilidadeParaRemover?.nome }}</strong>?</p>
            
            <div class="buttons is-right mt-4">
              <button class="button" @click="cancelarRemocao">Cancelar</button>
              <button 
                class="button is-danger" 
                :class="{'is-loading': removendoHabilidade}"
                @click="removerHabilidade"
              >
                Confirmar Remoção
              </button>
            </div>
          </div>
        </div>
        <button class="modal-close is-large" aria-label="close" @click="cancelarRemocao"></button>
      </div>

      <!-- Mensagem de erro -->
      <div v-if="erro" class="notification is-danger">
        <button class="delete" @click="erro = ''"></button>
        <strong>Erro:</strong> {{ erro }}
        <p v-if="erro.includes('500')" class="mt-2">
          <small>Parece que ocorreu um erro no servidor. Os dados dos filtros serão carregados em modo mockado para permitir visualização.</small>
        </p>
      </div>
      
      <!-- O aviso sobre API foi removido porque não é mais necessário -->
    </div>
    
    <template #footer>
      <button class="button" @click="fecharModal">Fechar</button>
    </template>
  </Modal>
</template>

<script setup lang="ts">
import Modal from '@/components/shared/Modal.vue';
import type { Ficha } from '@/models';
import { fichaService } from '@/services/api.service';
import { useFichaStore } from '@/stores/ficha.store';
import { onMounted, ref, watch } from 'vue';
import { HabilidadeItem } from './elementos';

// Props e emits
const props = defineProps<{
  isOpen: boolean;
  ficha?: Ficha;
}>();

const emit = defineEmits<{
  (e: 'close'): void;
  (e: 'habilidadeAdicionada', habilidadeId: number): void;
  (e: 'habilidadeRemovida', habilidadeId: number): void;
}>();

// Estados
const fichaStore = useFichaStore();
const activeTab = ref('todas');
const erro = ref('');

// Estado para busca e habilidades
const buscarHabilidadesDisponiveis = ref('');
const habilidadesDisponiveis = ref<any[]>([]);
const carregandoHabilidades = ref(false);
const adicionandoHabilidade = ref<number | null>(null);
const classesDisponiveis = ref<any[]>([]);
const racasDisponiveis = ref<any[]>([]);
const origensDisponiveis = ref<any[]>([]); // Definição da variável que faltava
const carregandoDadosFiltro = ref(false);
const descricoesVisiveisHabilidades = ref<{[key: number]: boolean}>({});
const filtros = ref({
  origem: null as string | null,
  classe: null as number | null,
  raca: null as number | null,
  nivel: null as number | null,
  tipoGeral: null as string | null,
  tipoOrigem: null as string | null
});
const filtrosAplicados = ref(false);

// Estado para remoção
const habilidadeParaRemover = ref<any | null>(null);
const removendoHabilidade = ref(false);

// Funções auxiliares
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

// Função para alternar a visibilidade da descrição da habilidade
function toggleDescricaoHabilidade(habilidadeId: number) {
  descricoesVisiveisHabilidades.value[habilidadeId] = !descricoesVisiveisHabilidades.value[habilidadeId];
}// Verificar se o personagem já possui a habilidade
function possuiHabilidade(habilidadeId: number): boolean {
  if (!props.ficha?.habilidades) {
    return false;
  }
  
  return props.ficha.habilidades.some((hab: any) => hab.id === habilidadeId);
}

  // Selecionar aba e aplicar filtro inicial
function selecionarAba(aba: string) {
  activeTab.value = aba;
  
  // Redefinir filtros baseado na aba selecionada
  limparFiltros();
  
  // Aplicar filtro específico da aba
  switch(aba) {
    case 'origens':
      // Configuramos o tipo de origem para filtrar habilidades de origem
      filtros.value.tipoOrigem = 'or'; // Código para habilidades de origem
      break;
    case 'racas':
      filtros.value.tipoOrigem = 'rc'; // Código para habilidades de raça
      break;
    case 'classes':
      filtros.value.tipoOrigem = 'cl'; // Código para habilidades de classe
      break;
    case 'gerais':
      filtros.value.tipoOrigem = 'ge'; // Código para habilidades gerais
      break;
    case 'destinos':
      filtros.value.tipoOrigem = 'de'; // Código para habilidades de destino
      break;
    case 'tormentas':
      filtros.value.tipoOrigem = 'to'; // Código para habilidades de tormenta
      break;
    case 'outros':
      filtros.value.tipoOrigem = 'ou'; // Código para outras habilidades
      break;
    default:
      // Aba 'todas': sem filtros específicos
      break;
  }
  
  // Buscar habilidades com os filtros da aba
  filtrosAplicados.value = aba !== 'todas';
  buscarHabilidades();
}

// Gerenciar Habilidades
async function adicionarHabilidade(habilidade: any) {
  if (!props.ficha) {
    erro.value = 'Ficha do personagem não encontrada';
    return;
  }
  
  adicionandoHabilidade.value = habilidade.id;
  erro.value = '';
  
  try {
    // Verifica se a habilidade é mockada (ID > 99000)
    if (habilidade.id > 99000) {
      // Para habilidades mockadas, exibir uma mensagem especial
      erro.value = "Esta é uma habilidade de exemplo e não pode ser adicionada devido a problemas no servidor. Tente novamente mais tarde.";
      return;
    }

    await fichaService.adicionarHabilidade(props.ficha.id, habilidade.id);
    
    // Recarrega a ficha para obter a lista atualizada
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Emite evento de habilidade adicionada
    emit('habilidadeAdicionada', habilidade.id);
    
  } catch (error: any) {
    console.error('Erro ao adicionar habilidade:', error);
    
    if (error.response?.status === 500) {
      erro.value = "Erro no servidor ao adicionar habilidade. Por favor, tente novamente mais tarde.";
    } else {
      erro.value = error.message || 'Ocorreu um erro ao adicionar a habilidade.';
    }
  } finally {
    adicionandoHabilidade.value = null;
  }
}

function confirmarRemoverHabilidade(habilidade: any) {
  habilidadeParaRemover.value = habilidade;
}

function cancelarRemocao() {
  habilidadeParaRemover.value = null;
  removendoHabilidade.value = false;
}

async function removerHabilidade() {
  if (!props.ficha || !habilidadeParaRemover.value) {
    erro.value = 'Dados incompletos';
    return;
  }
  
  removendoHabilidade.value = true;
  erro.value = '';
  
  try {
    await fichaService.removerHabilidade(props.ficha.id, habilidadeParaRemover.value.id);
    
    // Recarrega a ficha para obter a lista atualizada
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Emite evento de habilidade removida
    emit('habilidadeRemovida', habilidadeParaRemover.value.id);
    
    // Fecha o diálogo de confirmação
    habilidadeParaRemover.value = null;
    
  } catch (error: any) {
    console.error('Erro ao remover habilidade:', error);
    erro.value = error.message || 'Ocorreu um erro ao remover a habilidade.';
  } finally {
    removendoHabilidade.value = false;
  }
}

// Buscar habilidades disponíveis com filtros
async function buscarHabilidades() {
  if (!props.ficha) {
    return;
  }
  
  carregandoHabilidades.value = true;
  erro.value = '';
  
  try {
    // Preparar filtros de acordo com a aba ativa
    const filtrosAplicar = filtrosAplicados.value ? { ...filtros.value } : null;
    
    // Chamada para API com filtros
    console.log(`Buscando habilidades para ${props.ficha.id} com filtros:`, filtrosAplicar);
    
    // Verificar se temos problema de rede antes de fazer a chamada
    const online = navigator.onLine;
    if (!online) {
      throw new Error('Você parece estar offline. Verifique sua conexão com a internet.');
    }
    
    // Adicionar timeout para evitar espera infinita
    const timeoutPromise = new Promise((_, reject) => {
      setTimeout(() => reject(new Error('Tempo esgotado ao tentar conectar com o servidor.')), 8000);
    });
    
    // Fazer requisição com timeout
    const fetchPromise = fichaService.buscarHabilidadesDisponiveis(
      props.ficha.id, 
      buscarHabilidadesDisponiveis.value,
      filtrosAplicar
    );
    
    // Race entre o timeout e a requisição
    habilidadesDisponiveis.value = await Promise.race([fetchPromise, timeoutPromise]);
    
    // Filtragem adicional no cliente quando necessário
    if (filtrosAplicados.value && activeTab.value !== 'todas' && filtros.value.tipoOrigem) {
      console.log(`Filtrando ${habilidadesDisponiveis.value.length} habilidades por tipo: ${filtros.value.tipoOrigem}`);
      habilidadesDisponiveis.value = habilidadesDisponiveis.value.filter(h => h.origem === filtros.value.tipoOrigem);
    }
    
  } catch (error: any) {
    console.error('Erro ao buscar habilidades:', error);
    
    if (error.response?.status === 500) {
      erro.value = "Erro no servidor ao buscar habilidades. O endpoint de habilidades disponíveis pode estar com problemas.";
      
      // Se erro 500, criar algumas habilidades mockadas com base no tipo atual
      if (filtrosAplicados.value && filtros.value.origem) {
        const tipoHabilidade = filtros.value.origem;
        const tipoNome = getOrigemDisplay(tipoHabilidade);
        
        // Gerar algumas habilidades mockadas para visualização baseadas no tipo
        let mockHabilidades = [];
        
        if (tipoHabilidade === 'rc') {
          // Habilidades mockadas de raça
          mockHabilidades = [
            {
              id: 99001,
              nome: `Visão na Penumbra`,
              descricao: "Você consegue enxergar na penumbra como se fosse luz normal.",
              origem: tipoHabilidade,
              ativo: false,
              nivel_habilidade: 1
            },
            {
              id: 99002,
              nome: `Conhecimento das Rochas`,
              descricao: "Você recebe +2 em testes para identificar ou avaliar rochas e metais.",
              origem: tipoHabilidade,
              ativo: true,
              nivel_habilidade: 1
            }
          ];
        } else if (tipoHabilidade === 'cl') {
          // Habilidades mockadas de classe
          mockHabilidades = [
            {
              id: 99003,
              nome: `Ataque Especial`,
              descricao: "Você pode gastar 1PM para receber +2 no próximo ataque.",
              origem: tipoHabilidade,
              ativo: false,
              nivel_habilidade: 1
            },
            {
              id: 99004,
              nome: `Especialização em Armaduras`,
              descricao: "Você recebe +2 na defesa quando usando armaduras pesadas.",
              origem: tipoHabilidade,
              ativo: true,
              nivel_habilidade: 2
            }
          ];
        } else if (tipoHabilidade === 'or') {
          // Habilidades mockadas de origem
          mockHabilidades = [
            {
              id: 99005,
              nome: `Estudioso`,
              descricao: "Você é treinado em duas perícias de Conhecimento a sua escolha.",
              origem: tipoHabilidade,
              ativo: false,
              nivel_habilidade: 1
            },
            {
              id: 99006,
              nome: `Esse Cheiro...`,
              descricao: "Você recebe +2 em testes de Sobrevivência para rastrear.",
              origem: tipoHabilidade,
              ativo: true,
              nivel_habilidade: 1
            }
          ];
        } else {
          // Habilidades gerais
          mockHabilidades = [
            {
              id: 99007,
              nome: `Exemplo de habilidade de ${tipoNome}`,
              descricao: "Esta é uma habilidade mockada para fins de visualização. O endpoint de habilidades está retornando erro 500.",
              origem: tipoHabilidade,
              ativo: false,
              nivel_habilidade: 1
            },
            {
              id: 99008,
              nome: `Outra habilidade de ${tipoNome}`,
              descricao: "Esta é outra habilidade mockada para demonstrar o funcionamento da interface.",
              origem: tipoHabilidade,
              ativo: true,
              nivel_habilidade: 2
            }
          ];
        }
        
        habilidadesDisponiveis.value = mockHabilidades;
        return; // Já populamos habilidades mockadas, não precisa limpar
      }
    } else {
      erro.value = error.message || 'Ocorreu um erro ao buscar habilidades.';
    }
    
    habilidadesDisponiveis.value = [];
  } finally {
    carregandoHabilidades.value = false;
  }
}

function aplicarFiltros() {
  filtrosAplicados.value = true;
  buscarHabilidades();
}

function limparFiltros() {
  filtros.value = {
    origem: null,
    classe: null,
    raca: null,
    nivel: null,
    tipoGeral: null,
    tipoOrigem: null
  };
  filtrosAplicados.value = false;
}

// Fechar modal
function fecharModal() {
  // Reiniciar estados
  activeTab.value = 'todas';
  buscarHabilidadesDisponiveis.value = '';
  erro.value = '';
  habilidadeParaRemover.value = null;
  removendoHabilidade.value = false;
  filtrosAplicados.value = false;
  
  // Resetar filtros
  limparFiltros();
  
  // Fechar modal
  emit('close');
}

// Observar mudanças no modal e buscar habilidades sempre que texto de busca mudar
watch(buscarHabilidadesDisponiveis, () => {
  buscarHabilidades();
});

// Função para buscar dados de criação (origens, raças, classes)
async function buscarDadosCriacao() {
  if (!props.ficha?.id) return;
  
  carregandoDadosFiltro.value = true;
  
  try {
    // Tentar buscar dados do endpoint dados-criacao usando apiClient para consistência
    const response = await fichaService.buscarDadosCriacao();
    
    if (response && response.origens) {
      // Atualizar dados de filtro
      origensDisponiveis.value = response.origens || [];
      racasDisponiveis.value = response.racas || [];
      classesDisponiveis.value = response.classes || [];
    } else {
      console.warn('Endpoint dados-criacao retornou status:', response.status);
      // Usar dados do personagem como fallback
      usePersonagemDataAsFallback();
    }
  } catch (error) {
    console.error('Erro ao buscar dados de criação:', error);
    
    // Se falhar, tentar endpoints individuais (mesmo que não existam)
    try {
      // Criando dados mockados para desenvolvimento
      origensDisponiveis.value = [
        { id: 1, nome: 'Acadêmico' },
        { id: 2, nome: 'Amigo dos Animais' },
        { id: 3, nome: 'Artesão' },
        { id: 4, nome: 'Artista' },
        { id: 5, nome: 'Assistente de Laboratório' },
        { id: 6, nome: 'Batedor' },
        { id: 7, nome: 'Capanga' },
        { id: 8, nome: 'Charlatão' },
        { id: 9, nome: 'Circense' },
        { id: 10, nome: 'Criminoso' },
      ];
      
      racasDisponiveis.value = [
        { id: 1, nome: 'Humano' },
        { id: 2, nome: 'Anão' },
        { id: 3, nome: 'Dahllan' },
        { id: 4, nome: 'Elfo' },
        { id: 5, nome: 'Goblin' },
        { id: 6, nome: 'Lefou' },
        { id: 7, nome: 'Minotauro' },
        { id: 8, nome: 'Qareen' },
        { id: 9, nome: 'Golem' },
        { id: 10, nome: 'Hynne' },
        { id: 11, nome: 'Kliren' },
        { id: 12, nome: 'Medusa' },
        { id: 13, nome: 'Osteon' },
        { id: 14, nome: 'Sereia/Tritão' },
        { id: 15, nome: 'Sílfide' },
        { id: 16, nome: 'Sulfure' },
        { id: 17, nome: 'Trog' }
      ];
      
      if (!classesDisponiveis.value.length) {
        classesDisponiveis.value = [
          { id: 1, nome: 'Arcanista' },
          { id: 2, nome: 'Bárbaro' },
          { id: 3, nome: 'Bardo' },
          { id: 4, nome: 'Bucaneiro' },
          { id: 5, nome: 'Caçador' },
          { id: 6, nome: 'Cavaleiro' },
          { id: 7, nome: 'Clérigo' },
          { id: 8, nome: 'Druida' },
          { id: 9, nome: 'Guerreiro' },
          { id: 10, nome: 'Inventor' },
          { id: 11, nome: 'Ladino' },
          { id: 12, nome: 'Lutador' },
          { id: 13, nome: 'Nobre' },
          { id: 14, nome: 'Paladino' }
        ];
      }
    } catch (fallbackError) {
      console.error('Erro ao criar dados mockados:', fallbackError);
      usePersonagemDataAsFallback();
    }
  } finally {
    carregandoDadosFiltro.value = false;
  }
}

// Função para usar dados do personagem como fallback
function usePersonagemDataAsFallback() {
  if (!props.ficha) return;
  
  try {
    // Usar origens da ficha como fallback
    if (props.ficha.origens && Array.isArray(props.ficha.origens)) {
      origensDisponiveis.value = props.ficha.origens;
    } else {
      // Adicionar algumas origens padrão caso não existam na ficha
      origensDisponiveis.value = [
        { id: 1, nome: 'Acadêmico' },
        { id: 2, nome: 'Amigo dos Animais' },
        { id: 3, nome: 'Artista' }
      ];
    }
    
    // Usar raças da ficha como fallback
    if (props.ficha.racas && Array.isArray(props.ficha.racas)) {
      racasDisponiveis.value = props.ficha.racas;
    } else {
      // Adicionar algumas raças padrão caso não existam na ficha
      racasDisponiveis.value = [
        { id: 1, nome: 'Humano' },
        { id: 2, nome: 'Anão' },
        { id: 3, nome: 'Elfo' }
      ];
    }
    
    // Extrair classes dos níveis de classe
    if (props.ficha.niveisClasse && Array.isArray(props.ficha.niveisClasse)) {
      classesDisponiveis.value = props.ficha.niveisClasse
        .filter(nc => nc.classe) // Filtra apenas entradas com classe definida
        .map(nc => ({
          id: nc.classe?.id || 0,
          nome: nc.classe?.nome || 'Desconhecida'
        }));
    } else {
      // Adicionar algumas classes padrão caso não existam níveis de classe
      classesDisponiveis.value = [
        { id: 1, nome: 'Guerreiro' },
        { id: 2, nome: 'Mago' },
        { id: 3, nome: 'Ladino' }
      ];
    }
  } catch (error) {
    console.error('Erro ao usar dados da ficha como fallback:', error);
  }
}

// Carregar dados ao montar
onMounted(async () => {
  // Carregar classes e raças disponíveis para os filtros, se disponível
  if (props.ficha?.id) {
    try {
      // Carregar dados para filtros
      await buscarDadosCriacao();
      
      // Tenta buscar classes disponíveis pela API de classes disponíveis (não a API de classes geral)
      const classesAPI = await fichaService.buscarClassesDisponiveis(props.ficha.id);
      if (classesAPI && classesAPI.length > 0) {
        classesDisponiveis.value = classesAPI;
      }
    } catch (error) {
      console.error('Erro ao carregar dados para filtros:', error);
      
      // Se não conseguir carregar, usar lista básica dos níveis de classe para não impedir o uso
      if (props.ficha.niveisClasse && classesDisponiveis.value.length === 0) {
        classesDisponiveis.value = props.ficha.niveisClasse
          .filter(nc => nc.classe) // Filtra apenas entradas com classe definida
          .map(nc => ({
            id: nc.classe?.id || 0,
            nome: nc.classe?.nome || 'Desconhecida'
          }));
      }
    }
  }
});

// Observar mudanças no modal e ficha
watch(() => props.isOpen, async (isOpen) => {
  if (isOpen && props.ficha) {
    // Quando o modal é aberto, buscar dados de criação e habilidades
    await buscarDadosCriacao();
    await buscarHabilidades();
  }
});
</script>

<style scoped>
.habilidades-modal {
  max-height: 70vh;
  overflow-y: auto;
  padding-right: 0.5rem;
}

.tab-content {
  padding: 1rem 0;
}

.habilidades-lista {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.habilidade-item {
  position: relative;
  padding: 1.25rem;
}

.habilidade-cabecalho {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.75rem;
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

.habilidade-descricao {
  font-size: 0.95rem;
}

.habilidade-descricao p {
  margin-top: 0.25rem;
  white-space: pre-line;
}

.habilidade-descricao-preview {
  font-size: 0.95rem;
  color: #666;
  margin-top: 0.5rem;
}

.habilidade-descricao-preview p {
  margin-bottom: 0.5rem;
  font-style: italic;
}

.filtros-container {
  padding: 0.75rem;
  background-color: #f5f5f5;
  border-radius: 4px;
  margin-bottom: 1.5rem;
}
</style>
