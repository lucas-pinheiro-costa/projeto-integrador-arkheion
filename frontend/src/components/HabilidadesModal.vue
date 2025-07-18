<template>
  <div class="modal-container" v-if="show">
    <div class="modal-backdrop" @click="fecharModal"></div>
    <div class="modal-content">
      <div class="modal-header">
        <h2>Habilidades Disponíveis</h2>
        <button class="close-button" @click="fecharModal">&times;</button>
      </div>
      
      <div class="modal-body">
        <!-- Abas de Filtro -->
        <div class="tabs">
          <button 
            v-for="tab in tabs" 
            :key="tab.id"
            :class="['tab-button', { active: currentTab === tab.id }]"
            @click="currentTab = tab.id">
            {{ tab.name }}
          </button>
        </div>
        
        <!-- Conteúdo da aba atual -->
        <div class="tab-content">
          <!-- Exibe uma mensagem de carregamento ou erro -->
          <div v-if="loading" class="loading-message">
            Carregando habilidades...
          </div>
          <div v-else-if="error" class="error-message">
            {{ error }}
          </div>
          
          <!-- Filtros específicos para cada aba -->
          <div v-else class="filter-section">
            <!-- Aba Todas -->
            <div v-if="currentTab === 'todas'" class="filter-container">
              <input 
                type="text" 
                v-model="searchQuery" 
                placeholder="Buscar habilidades..." 
                class="search-input"
                @input="buscarHabilidades"
              />
            </div>
            
            <!-- Aba Origens -->
            <div v-else-if="currentTab === 'origens'" class="filter-container">
              <div class="select-container">
                <label>Selecione a origem:</label>
                <select v-model="filtroOrigem" @change="buscarHabilidades">
                  <option value="">Todas as origens</option>
                  <option v-for="origem in origens" :key="origem.id" :value="origem.id">
                    {{ origem.nome }}
                  </option>
                </select>
              </div>
            </div>
            
            <!-- Aba Raças -->
            <div v-else-if="currentTab === 'racas'" class="filter-container">
              <div class="select-container">
                <label>Selecione a raça:</label>
                <select v-model="filtroRaca" @change="buscarHabilidades">
                  <option value="">Todas as raças</option>
                  <option v-for="raca in racas" :key="raca.id" :value="raca.id">
                    {{ raca.nome }}
                  </option>
                </select>
              </div>
            </div>
            
            <!-- Aba Classes -->
            <div v-else-if="currentTab === 'classes'" class="filter-container">
              <div class="select-container">
                <label>Selecione a classe:</label>
                <select v-model="filtroClasse" @change="buscarHabilidades">
                  <option value="">Todas as classes</option>
                  <option v-for="classe in classes" :key="classe.id" :value="classe.id">
                    {{ classe.nome }}
                  </option>
                </select>
              </div>
            </div>
            
            <!-- Aba Gerais -->
            <div v-else-if="currentTab === 'gerais'" class="filter-container">
              <input 
                type="text" 
                v-model="searchQuery" 
                placeholder="Buscar habilidades gerais..." 
                class="search-input"
                @input="buscarHabilidades"
              />
            </div>
          </div>
          
          <!-- Lista de Habilidades -->
          <div class="habilidades-list">
            <div v-if="habilidadesFiltradas.length === 0" class="no-results">
              Nenhuma habilidade encontrada para os filtros selecionados.
            </div>
            <div 
              v-for="habilidade in habilidadesFiltradas" 
              :key="habilidade.id"
              class="habilidade-item"
            >
              <div class="habilidade-header">
                <span class="habilidade-nome">{{ habilidade.nome }}</span>
                <button 
                  class="add-button" 
                  @click="adicionarHabilidade(habilidade.id)"
                  :disabled="adicionandoHabilidade"
                >
                  Adicionar
                </button>
              </div>
              <div class="habilidade-descricao">
                {{ habilidade.descricao }}
              </div>
              <div class="habilidade-info">
                <span class="habilidade-tipo">{{ getTipoHabilidade(habilidade.origem) }}</span>
                <span v-if="habilidade.nivel_habilidade" class="habilidade-nivel">
                  Nível: {{ habilidade.nivel_habilidade }}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script lang="ts">
import { defineComponent, ref, onMounted, computed, watch } from 'vue';
import { fichaService } from '@/services/api.service';
import apiClient from '@/services/api.service';

export default defineComponent({
  name: 'HabilidadesModal',
  props: {
    show: {
      type: Boolean,
      default: false
    },
    personagemId: {
      type: Number,
      required: true
    }
  },
  emits: ['close', 'habilidadeAdicionada'],
  
  setup(props, { emit }) {
    // Estado do componente
    const loading = ref(false);
    const error = ref('');
    const habilidades = ref<any[]>([]);
    const origens = ref<any[]>([]);
    const racas = ref<any[]>([]);
    const classes = ref<any[]>([]);
    const currentTab = ref('todas');
    const searchQuery = ref('');
    const filtroOrigem = ref('');
    const filtroRaca = ref('');
    const filtroClasse = ref('');
    const adicionandoHabilidade = ref(false);

    // Lista de abas disponíveis
    const tabs = [
      { id: 'todas', name: 'Todas' },
      { id: 'origens', name: 'Origens' },
      { id: 'racas', name: 'Raças' },
      { id: 'classes', name: 'Classes' },
      { id: 'gerais', name: 'Gerais' }
    ];

    // Buscar habilidades disponíveis
    const buscarHabilidades = async () => {
      if (!props.personagemId) return;

      loading.value = true;
      error.value = '';
      
      try {
        // Preparar filtros baseados na aba atual
        const filtros: any = {};
        
        if (currentTab.value === 'origens' && filtroOrigem.value) {
          filtros.origem = filtroOrigem.value;
        } else if (currentTab.value === 'racas' && filtroRaca.value) {
          filtros.raca = filtroRaca.value;
        } else if (currentTab.value === 'classes' && filtroClasse.value) {
          filtros.classe = filtroClasse.value;
        } else if (currentTab.value === 'gerais') {
          filtros.origem = 'ge'; // Código para habilidades gerais
        }

        const resultado = await fichaService.buscarHabilidadesDisponiveis(
          props.personagemId, 
          searchQuery.value, 
          filtros
        );
        
        habilidades.value = resultado;
      } catch (e: any) {
        console.error('Erro ao buscar habilidades:', e);
        error.value = e.message || 'Erro ao buscar habilidades. Tente novamente.';
        habilidades.value = [];
      } finally {
        loading.value = false;
      }
    };

    // Buscar dados para os filtros (origens, raças, classes)
    const buscarDadosFiltros = async () => {
      try {
        // Tentar buscar dados de criação que contém origens, raças e classes
        const response = await apiClient.get('/personagem/dados-criacao/');
        
        if (response.data) {
          origens.value = response.data.origens || [];
          racas.value = response.data.racas || [];
          classes.value = response.data.classes || [];
        }
      } catch (e) {
        console.error('Erro ao buscar dados para filtros:', e);
        // Tentar buscar endpoints individuais se o endpoint combinado falhar
        try {
          // Tenta buscar origens
          const origensResponse = await apiClient.get('/origens/');
          origens.value = origensResponse.data || [];
        } catch (origensError) {
          console.error('Erro ao buscar origens:', origensError);
        }

        try {
          // Tenta buscar raças
          const racasResponse = await apiClient.get('/racas/');
          racas.value = racasResponse.data || [];
        } catch (racasError) {
          console.error('Erro ao buscar raças:', racasError);
        }

        try {
          // Tenta buscar classes
          const classesResponse = await apiClient.get('/classes/');
          classes.value = classesResponse.data || [];
        } catch (classesError) {
          console.error('Erro ao buscar classes:', classesError);
        }
      }
    };

    // Adicionar uma habilidade ao personagem
    const adicionarHabilidade = async (habilidadeId: number) => {
      if (!props.personagemId || adicionandoHabilidade.value) return;
      
      adicionandoHabilidade.value = true;
      
      try {
        await fichaService.adicionarHabilidade(props.personagemId, habilidadeId);
        emit('habilidadeAdicionada', habilidadeId);
        
        // Recarregar a lista após adicionar
        await buscarHabilidades();
      } catch (e: any) {
        console.error('Erro ao adicionar habilidade:', e);
        error.value = e.message || 'Erro ao adicionar habilidade. Tente novamente.';
      } finally {
        adicionandoHabilidade.value = false;
      }
    };

    // Fechar o modal
    const fecharModal = () => {
      emit('close');
    };

    // Obter o tipo de habilidade baseado no código
    const getTipoHabilidade = (codigo: string) => {
      const tipos: Record<string, string> = {
        'rc': 'Raça',
        'or': 'Origem',
        'cl': 'Classe',
        'ge': 'Geral',
        'de': 'Destino',
        'to': 'Tormenta',
        'ou': 'Outro'
      };
      
      return tipos[codigo] || 'Desconhecido';
    };

    // Habilidades filtradas com base na aba atual
    const habilidadesFiltradas = computed(() => {
      if (!habilidades.value || habilidades.value.length === 0) {
        return [];
      }
      
      let resultado = [...habilidades.value];
      
      // Aplicar filtro adicional baseado na aba atual
      if (currentTab.value === 'origens') {
        resultado = resultado.filter(h => h.origem === 'or');
      } else if (currentTab.value === 'racas') {
        resultado = resultado.filter(h => h.origem === 'rc');
      } else if (currentTab.value === 'classes') {
        resultado = resultado.filter(h => h.origem === 'cl');
      } else if (currentTab.value === 'gerais') {
        resultado = resultado.filter(h => h.origem === 'ge');
      }
      
      return resultado;
    });

    // Observa mudanças na aba atual
    watch(currentTab, () => {
      // Limpar filtros específicos ao mudar de aba
      searchQuery.value = '';
      
      // Buscar habilidades quando mudar de aba
      buscarHabilidades();
    });

    // Observa quando o modal é aberto
    watch(() => props.show, (newValue) => {
      if (newValue) {
        // Quando o modal é aberto, busca os dados
        buscarHabilidades();
        buscarDadosFiltros();
      }
    });

    // Carregar dados quando o componente é montado, se o modal já estiver aberto
    onMounted(() => {
      if (props.show) {
        buscarHabilidades();
        buscarDadosFiltros();
      }
    });

    return {
      loading,
      error,
      habilidades,
      origens,
      racas,
      classes,
      currentTab,
      searchQuery,
      filtroOrigem,
      filtroRaca,
      filtroClasse,
      tabs,
      habilidadesFiltradas,
      buscarHabilidades,
      adicionarHabilidade,
      fecharModal,
      getTipoHabilidade,
      adicionandoHabilidade
    };
  }
});
</script>

<style scoped>
.modal-container {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-backdrop {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
}

.modal-content {
  position: relative;
  width: 80%;
  max-width: 800px;
  max-height: 90vh;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  border-bottom: 1px solid #e1e1e1;
}

.modal-header h2 {
  margin: 0;
  color: #333;
  font-size: 1.5rem;
}

.close-button {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #666;
}

.close-button:hover {
  color: #333;
}

.modal-body {
  padding: 20px;
  overflow-y: auto;
  flex: 1;
}

.tabs {
  display: flex;
  border-bottom: 1px solid #e1e1e1;
  margin-bottom: 20px;
}

.tab-button {
  padding: 10px 16px;
  background: none;
  border: none;
  border-bottom: 2px solid transparent;
  cursor: pointer;
  font-weight: 500;
  color: #666;
}

.tab-button.active {
  border-bottom-color: #4b70e2;
  color: #4b70e2;
}

.tab-content {
  margin-top: 20px;
}

.filter-section {
  margin-bottom: 20px;
}

.filter-container {
  margin-bottom: 16px;
}

.select-container {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.select-container label {
  font-weight: 500;
  color: #333;
}

.select-container select,
.search-input {
  padding: 8px 12px;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-size: 1rem;
}

.habilidades-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.habilidade-item {
  border: 1px solid #e1e1e1;
  border-radius: 6px;
  padding: 16px;
  background-color: #f9f9f9;
}

.habilidade-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.habilidade-nome {
  font-weight: 600;
  font-size: 1.1rem;
  color: #333;
}

.add-button {
  padding: 6px 12px;
  background-color: #4b70e2;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.add-button:hover {
  background-color: #3a5bc0;
}

.add-button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.habilidade-descricao {
  margin-bottom: 12px;
  color: #555;
  font-size: 0.95rem;
  line-height: 1.5;
}

.habilidade-info {
  display: flex;
  gap: 16px;
  font-size: 0.85rem;
}

.habilidade-tipo {
  color: #4b70e2;
  font-weight: 500;
}

.habilidade-nivel {
  color: #666;
}

.loading-message,
.error-message,
.no-results {
  text-align: center;
  padding: 24px;
  color: #666;
}

.error-message {
  color: #e53935;
}
</style>
