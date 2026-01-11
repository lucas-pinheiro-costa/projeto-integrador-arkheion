<template>
  <Modal 
    :is-open="isOpen" 
    title="Gerenciar Ataques" 
    size="large" 
    @close="fechar"
  >
    <div class="tabs">
      <ul>
        <li :class="{ 'is-active': activeTab === 'adicionar' }">
          <a @click="activeTab = 'adicionar'">Adicionar Ataques</a>
        </li>
        <li :class="{ 'is-active': activeTab === 'gerenciar' }">
          <a @click="activeTab = 'gerenciar'">Gerenciar Existentes</a>
        </li>
      </ul>
    </div>
        
    <!-- Tab de Adicionar Ataques -->
    <div v-if="activeTab === 'adicionar'">
      <div class="field">
        <div class="control">
          <input class="input" type="text" v-model="busca" placeholder="Buscar ataques..." />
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
            </select>
          </div>
        </div>

        <div class="control">
          <div class="select is-small">
            <select v-model="filtros.tipoDano">
              <option value="">Todos os Tipos de Dano</option>
              <option value="imp">Impacto</option>
              <option value="per">Perfuração</option>
              <option value="cor">Corte</option>
              <option value="men">Mental</option>
              <option value="acd">Ácido</option>
              <option value="ele">Eletricidade</option>
              <option value="esc">Essência</option>
              <option value="fog">Fogo</option>
              <option value="fri">Frio</option>
              <option value="luz">Luz</option>
              <option value="tre">Trevas</option>
              <option value="ven">Veneno</option>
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
        
        <!-- Segundo filtro específico -->
        <div class="control" v-if="['rc', 'or', 'cl'].includes(filtros.origem)">
          <div class="select is-small">
            <select v-model="filtros.especifico">
              <option value="">Todos</option>
              <template v-if="filtros.origem === 'rc'">
                <option v-for="raca in racasDisponiveis" :key="raca.id" :value="raca.id">
                  {{ raca.nome }}
                </option>
              </template>
              <template v-if="filtros.origem === 'or'">
                <option v-for="origem in origensDisponiveis" :key="origem.id" :value="origem.id">
                  {{ origem.nome }}
                </option>
              </template>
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
      
      <div v-else-if="!ataquesDisponiveis || ataquesDisponiveis.length === 0" class="notification is-info">
        Nenhum ataque disponível encontrado.
      </div>
      
      <div v-else class="ataques-lista">
        <ul>
          <li 
            v-for="ataque in ataquesDisponiveisFiltrados" 
            :key="ataque.id"
            :class="{'ataque-ja-adicionado': ataquePertenceAoPersonagem(ataque)}"
          >
            <AtaqueItem 
              :ataque="ataque" 
              :mostrarDescricao="descricoesVisiveis[ataque.id] || false"
              @toggle-descricao="toggleDescricao"
            >
              <template #botao-esquerda>
                <button 
                  v-if="!ataquePertenceAoPersonagem(ataque)"
                  class="button is-small is-success" 
                  @click="adicionarAtaque(ataque)"
                  title="Adicionar este ataque ao personagem"
                >
                  <span>Adicionar</span>
                </button>
                <button 
                  v-else
                  class="button is-small is-success" 
                  disabled
                  title="Este ataque já foi adicionado ao personagem"
                >
                  <span>Já Adicionado</span>
                </button>
              </template>
            </AtaqueItem>
          </li>
        </ul>
      </div>
    </div>
    
    <!-- Tab de Gerenciar Existentes -->
    <div v-if="activeTab === 'gerenciar'">
      <div class="field">
        <div class="control">
          <input class="input" type="text" v-model="buscaExistentes" placeholder="Filtrar ataques existentes..." />
        </div>
      </div>
      
      <div v-if="!ficha.ataques || ficha.ataques.length === 0" class="notification is-warning">
        O personagem não possui ataques para gerenciar.
      </div>
      
      <div v-else class="ataques-lista">
        <ul>
          <li v-for="ataque in ataquesExistentesFiltrados" :key="ataque.id">
            <AtaqueItem 
              :ataque="ataque" 
              :mostrarDescricao="descricoesVisiveisExistentes[ataque.id] || false"
              @toggle-descricao="toggleDescricaoExistente"
            >
              <template #botao-esquerda>
                <button class="button is-small is-danger" @click="removerAtaque(ataque)">
                  <span>Remover</span>
                </button>
              </template>
            </AtaqueItem>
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
import type { Ficha, Ataque } from '@/models';
import { fichaService } from '@/services/api.service';
import { computed, onMounted, ref, watch } from 'vue';
import { AtaqueItem } from './elementos';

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

const emit = defineEmits(['close', 'ataque-adicionado', 'ataque-removido']);

const activeTab = ref('adicionar');
const busca = ref('');
const buscaExistentes = ref('');
const ataquesDisponiveis = ref<Ataque[]>([]);
const carregando = ref(false);
const descricoesVisiveis = ref<Record<number, boolean>>({});
const descricoesVisiveisExistentes = ref<Record<number, boolean>>({});

const filtros = ref({
  origem: '',
  especifico: '',
  tipoDano: '',
  incluirHomebrew: false
});

const racasDisponiveis = ref<Array<{id: number, nome: string}>>([]);
const origensDisponiveis = ref<Array<{id: number, nome: string}>>([]);
const classesDisponiveis = ref<Array<{id: number, nome: string}>>([]);

const ataquesExistentesFiltrados = computed(() => {
  if (!props.ficha.ataques) return [];
  
  let ataquesFiltrados = [...props.ficha.ataques];
  
  if (buscaExistentes.value) {
    const termo = buscaExistentes.value.toLowerCase();
    ataquesFiltrados = ataquesFiltrados.filter(a => 
      a.nome?.toLowerCase().includes(termo) || 
      a.descricao?.toLowerCase().includes(termo)
    );
  }
  
  return ataquesFiltrados;
});

const ataquesDisponiveisFiltrados = computed(() => {
  let resultado = [...ataquesDisponiveis.value];
  
  if (busca.value) {
    const termo = busca.value.toLowerCase();
    resultado = resultado.filter(a => 
      a.nome?.toLowerCase().includes(termo) || 
      a.descricao?.toLowerCase().includes(termo)
    );
  }
  
  if (filtros.value.tipoDano) {
    resultado = resultado.filter(a => a.tipo_dano === filtros.value.tipoDano);
  }
  
  if (!filtros.value.incluirHomebrew) {
    resultado = resultado.filter(a => !a.homebrew);
  }
  
  return resultado;
});

function ataquePertenceAoPersonagem(ataque: Ataque): boolean {
  if (!props.ficha.ataques) return false;
  return props.ficha.ataques.some(a => a.id === ataque.id);
}

function toggleDescricao(ataqueId: number) {
  descricoesVisiveis.value[ataqueId] = !descricoesVisiveis.value[ataqueId];
}

function toggleDescricaoExistente(ataqueId: number) {
  descricoesVisiveisExistentes.value[ataqueId] = !descricoesVisiveisExistentes.value[ataqueId];
}

async function adicionarAtaque(ataque: Ataque) {
  try {
    await fichaService.adicionarAtaque(props.ficha.id, ataque.id);
    emit('ataque-adicionado', ataque);
    alert(`Ataque "${ataque.nome}" adicionado com sucesso!`);
  } catch (error) {
    console.error('Erro ao adicionar ataque:', error);
    alert('Erro ao adicionar ataque: ' + (error as Error).message);
  }
}

async function removerAtaque(ataque: Ataque) {
  if (!confirm(`Tem certeza que deseja remover o ataque "${ataque.nome}"?`)) return;
  
  try {
    await fichaService.removerAtaque(props.ficha.id, ataque.id);
    emit('ataque-removido', ataque);
    alert(`Ataque "${ataque.nome}" removido com sucesso!`);
  } catch (error) {
    console.error('Erro ao remover ataque:', error);
    alert('Erro ao remover ataque: ' + (error as Error).message);
  }
}

async function carregarAtaques() {
  carregando.value = true;
  try {
    const params: any = {};
    if (!filtros.value.incluirHomebrew) {
      params.homebrew = 'false';
    }
    
    const response = await fichaService.buscarAtaques(params);
    ataquesDisponiveis.value = response;
  } catch (error) {
    console.error('Erro ao carregar ataques:', error);
    // Não mostra alert, apenas loga o erro
  } finally {
    carregando.value = false;
  }
}

async function carregarOpcoesDeFiltragem() {
  try {
    const [racas, origens, classes] = await Promise.all([
      fichaService.buscarRacas(),
      fichaService.buscarOrigens(),
      fichaService.buscarClasses()
    ]);
    
    racasDisponiveis.value = racas;
    origensDisponiveis.value = origens;
    classesDisponiveis.value = classes;
  } catch (error) {
    console.error('Erro ao carregar opções de filtragem:', error);
  }
}

function fechar() {
  emit('close');
}

watch(() => props.isOpen, (newVal) => {
  if (newVal) {
    carregarAtaques();
    carregarOpcoesDeFiltragem();
    activeTab.value = 'adicionar';
    busca.value = '';
    buscaExistentes.value = '';
  }
});

watch(() => filtros.value.incluirHomebrew, () => {
  carregarAtaques();
});

onMounted(() => {
  if (props.isOpen) {
    carregarAtaques();
    carregarOpcoesDeFiltragem();
  }
});
</script>

<style scoped>
.ataques-lista {
  max-height: 500px;
  overflow-y: auto;
}

.ataques-lista ul {
  list-style: none;
  padding: 0;
}

.ataques-lista li {
  margin-bottom: 0.75rem;
}

.ataque-ja-adicionado {
  opacity: 0.6;
  background-color: #f5f5f5;
  border-radius: 6px;
  padding: 0.5rem;
}
</style>
