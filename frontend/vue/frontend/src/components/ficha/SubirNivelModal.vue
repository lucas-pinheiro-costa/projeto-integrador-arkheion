<template>
  <Modal :is-open="isOpen" title="Subir de Nível" @close="fecharModal">
    <div class="content">
      <p>Personagem: <strong>{{ ficha?.nome }}</strong></p>
      <p>Nível Atual: <strong>{{ ficha?.nivel }}</strong></p>

      <!-- Opções de subir nível -->
      <div class="tabs is-boxed mb-2">
        <ul>
          <li :class="{'is-active': activeTab === 'subirNivel'}">
            <a @click="activeTab = 'subirNivel'">
              Subir de Nível
            </a>
          </li>
          <li :class="{'is-active': activeTab === 'adicionarClasse'}">
            <a @click="activeTab = 'adicionarClasse'">
              Adicionar Classe
            </a>
          </li>
        </ul>
      </div>
      
      <!-- Tab: Subir Nível -->
      <div v-if="activeTab === 'subirNivel'" class="tab-content">
        <!-- Lista de classes existentes -->
        <div class="box" v-if="classesDoPersonagem.length > 1">
          <h3 class="title is-6">Escolha a Classe para Subir de Nível</h3>
          <ul>
            <li v-for="nivelClasse in classesDoPersonagem" :key="nivelClasse.id" class="mb-2">
              <div class="level">
                <div class="level-left">
                  <span>{{ nivelClasse.classe?.nome }} (Nível {{ nivelClasse.nivel }})</span>
                </div>
                <div class="level-right">
                  <button class="button is-primary is-small" @click="subirNivelClasse(nivelClasse)">
                    Subir Nível
                  </button>
                  <button class="button is-danger is-small ml-2" @click="confirmarRemoverClasse(nivelClasse)">
                    Remover Classe
                  </button>
                </div>
              </div>
            </li>
          </ul>
        </div>
        
        <div class="mb-4" v-if="classesDoPersonagem.length <= 1">
          <p class="has-text-weight-bold mb-2">Escolha uma opção:</p>
          
          <div class="field">
            <div class="control">
              <label class="radio">
                <input type="radio" name="opcaoNivel" :value="1" v-model="opcaoSelecionada">
                Subir para o nível {{ (ficha?.nivel || 0) + 1 }}
              </label>
            </div>
          </div>
          
          <div class="field">
            <div class="control">
              <label class="radio">
                <input type="radio" name="opcaoNivel" :value="2" v-model="opcaoSelecionada">
                Definir nível específico
              </label>
            </div>
          </div>
          
          <div class="field" v-if="opcaoSelecionada === 2">
            <div class="control">
              <input 
                class="input" 
                type="number" 
                min="1" 
                max="20" 
                v-model="nivelEspecifico"
                placeholder="Novo nível (1-20)"
              >
            </div>      
            <p class="help" v-if="nivelEspecifico !== null && nivelEspecifico < (ficha?.nivel || 0)">
              <span class="has-text-danger">Atenção: Você está reduzindo o nível.</span>
            </p>
          </div>
        </div>
      </div>
      
      <!-- Tab: Adicionar Nova Classe -->
      <div v-if="activeTab === 'adicionarClasse'" class="tab-content">
        <div class="field">
          <label class="label">Selecione uma Classe</label>
          <div class="control">
            <div class="select is-fullwidth">
              <select v-model="novaClasseId">
                <option :value="null" disabled>Selecione uma classe</option>
                <option v-for="classe in todasClasses" :key="classe.id" :value="classe.id">
                  {{ classe.nome }}
                </option>
              </select>
            </div>
          </div>
        </div>
        
        <div class="field">
          <div class="control">
            <button 
              class="button is-light is-fullwidth" 
              :class="{'is-loading': loading}" 
              @click="adicionarNovaClasse"
              :disabled="!novaClasseId"
            >
              Adicionar Classe
            </button>
          </div>
        </div>
      </div>
      
      <!-- Resumo dos efeitos -->
      <div class="notification is-light mt-4">
        <p class="has-text-weight-bold">Efeitos ao Subir de Nível:</p>
        <ul>
          <li>Aumento da vida e mana conforme classes</li>
          <li>Bônus de perícias atualizados</li>
          <li>Novas habilidades disponíveis</li>
        </ul>
      </div>

      <!-- Mensagem de erro -->
      <div v-if="erro" class="notification is-danger">
        {{ erro }}
      </div>
      
      <!-- Diálogo de confirmação para remover classe -->
      <div class="modal" :class="{'is-active': mostrarDialogoRemocao}">
        <div class="modal-background" @click="cancelarRemocao"></div>
        <div class="modal-content">
          <div class="box">
            <h4 class="title is-5">Confirmar remoção</h4>
            <p>Tem certeza que deseja remover a classe <strong>{{ classeParaRemover?.classe?.nome }}</strong>?</p>
            <p class="has-text-danger">Isso removerá {{ classeParaRemover?.nivel }} níveis do personagem.</p>
            
            <div class="buttons is-right mt-4">
              <button class="button" @click="cancelarRemocao">Cancelar</button>
              <button 
                class="button is-danger" 
                :class="{'is-loading': removendoClasse}"
                @click="removerClasse"
              >
                Confirmar Remoção
              </button>
            </div>
          </div>
        </div>
        <button class="modal-close is-large" aria-label="close" @click="cancelarRemocao"></button>
      </div>
    </div>
    
    <template #footer>
      <button 
        class="button is-success" 
        :class="{'is-loading': loading}" 
        @click="confirmarNivel" 
        :disabled="!podeSalvar"
        v-if="activeTab === 'subirNivel' && classesDoPersonagem.length <= 1"
      >
        Confirmar
      </button>
      <button class="button" @click="fecharModal">Fechar</button>
    </template>
  </Modal>
</template>

<script setup lang="ts">
import Modal from '@/components/shared/Modal.vue';
import type { Classe, Ficha, NivelClasseFicha } from '@/models';
import { fichaService } from '@/services/api.service';
import { useFichaStore } from '@/stores/ficha.store';
import { computed, onMounted, ref, watch } from 'vue';

const props = defineProps<{
  isOpen: boolean;
  ficha?: Ficha;
}>();

const emit = defineEmits(['close', 'nivelAtualizado']);

// Estados
const activeTab = ref('subirNivel');
const opcaoSelecionada = ref(1); // 1 = subir um nível, 2 = definir nível específico
const nivelEspecifico = ref<number | null>(null);
const loading = ref(false);
const erro = ref('');
const fichaStore = useFichaStore();

// Estado para adicionar nova classe
const novaClasseId = ref<number | null>(null);
const todasClasses = ref<Classe[]>([]);

// Estados para diálogo de remoção de classe
const mostrarDialogoRemocao = ref(false);
const classeParaRemover = ref<NivelClasseFicha | null>(null);
const removendoClasse = ref(false);

// Computed properties
const classesDoPersonagem = computed(() => {
  return props.ficha?.niveisClasse || [];
});

const podeSalvar = computed(() => {
  if (opcaoSelecionada.value === 1) return true;
  return opcaoSelecionada.value === 2 && nivelEspecifico.value !== null && nivelEspecifico.value >= 1;
});

// Métodos
async function confirmarNivel() {
  if (!props.ficha) return;
  
  loading.value = true;
  erro.value = '';
  
  try {
    // Obter o ID da primeira classe do personagem (classe principal)
    const classeId = props.ficha.niveisClasse[0]?.classe?.id;
    if (!classeId) {
      throw new Error("Personagem não possui uma classe");
    }
    
    if (opcaoSelecionada.value === 1) {
      // Subir um nível
      await fichaService.subirNivel(props.ficha.id);
      
      // Adicionar habilidades automaticamente com base no novo nível
      const novoNivel = props.ficha.nivel + 1;
      await fichaService.adicionarHabilidadesAutomaticamente(
        props.ficha.id, 
        classeId, 
        novoNivel
      );
    } else {
      // Definir nível específico
      if (nivelEspecifico.value !== null) {
        const nivelAnterior = props.ficha.nivel;
        
        await fichaService.setarNivel(props.ficha.id, nivelEspecifico.value);
        
        // Se estiver subindo de nível, adicionar habilidades de cada nível
        if (nivelEspecifico.value > nivelAnterior) {
          for (let nivel = nivelAnterior + 1; nivel <= nivelEspecifico.value; nivel++) {
            await fichaService.adicionarHabilidadesAutomaticamente(
              props.ficha.id,
              classeId,
              nivel
            );
          }
        }
      }
    }
    
    // Recarrega a ficha
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Notifica o componente pai que o nível foi atualizado
    emit('nivelAtualizado');
    
    // Fecha o modal
    fecharModal();
    
  } catch (error: any) {
    erro.value = error.response?.data?.detail || 'Ocorreu um erro ao atualizar o nível.';
  } finally {
    loading.value = false;
  }
}

async function subirNivelClasse(nivelClasse: NivelClasseFicha) {
  if (!props.ficha || !nivelClasse.classe) return;
  
  loading.value = true;
  erro.value = '';
  
  try {
    // Subir nível da classe
    await fichaService.subirNivelClasse(props.ficha.id, nivelClasse.classe.id);
    
    // Adicionar habilidades automaticamente com base no novo nível
    const novoNivel = nivelClasse.nivel + 1; // Incrementa o nível para obter o novo
    await fichaService.adicionarHabilidadesAutomaticamente(
      props.ficha.id, 
      nivelClasse.classe.id, 
      novoNivel
    );
    
    // Recarrega a ficha
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Notifica o componente pai que o nível foi atualizado
    emit('nivelAtualizado');
  } catch (error: any) {
    erro.value = error.response?.data?.detail || 'Ocorreu um erro ao subir de nível da classe.';
  } finally {
    loading.value = false;
  }
}

async function adicionarNovaClasse() {
  if (!props.ficha || !novaClasseId.value) return;
  
  loading.value = true;
  erro.value = '';
  
  try {
    // Adicionar a nova classe
    await fichaService.adicionarClasse(props.ficha.id, novaClasseId.value);
    
    // Adicionar habilidades automaticamente do nível 1 da classe
    await fichaService.adicionarHabilidadesAutomaticamente(
      props.ficha.id, 
      novaClasseId.value, 
      1 // Nível 1 da nova classe
    );
    
    // Recarrega a ficha
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Notifica o componente pai que o nível foi atualizado
    emit('nivelAtualizado');
    
    // Limpa a seleção
    novaClasseId.value = null;
    
    // Recarrega a lista de classes disponíveis
    const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id);
    todasClasses.value = classes;
    
    // Volta para a tab de subir nível
    activeTab.value = 'subirNivel';
  } catch (error: any) {
    erro.value = error.response?.data?.detail || 'Ocorreu um erro ao adicionar a classe.';
  } finally {
    loading.value = false;
  }
}

// Gerenciamento da remoção de classe
function confirmarRemoverClasse(nivelClasse: NivelClasseFicha) {
  classeParaRemover.value = nivelClasse;
  mostrarDialogoRemocao.value = true;
}

function cancelarRemocao() {
  mostrarDialogoRemocao.value = false;
  classeParaRemover.value = null;
}

async function removerClasse() {
  if (!props.ficha || !classeParaRemover.value?.classe) return;
  
  removendoClasse.value = true;
  erro.value = '';
  
  try {
    await fichaService.removerClasse(props.ficha.id, classeParaRemover.value.classe.id);
    // Recarrega a ficha
    await fichaStore.carregarFicha(props.ficha.id);
    // Notifica o componente pai que o nível foi atualizado
    emit('nivelAtualizado');
    // Recarrega a lista de classes disponíveis
    const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id);
    todasClasses.value = classes;
    // Fecha o diálogo
    mostrarDialogoRemocao.value = false;
    classeParaRemover.value = null;
  } catch (error: any) {
    erro.value = error.response?.data?.detail || 'Ocorreu um erro ao remover a classe.';
  } finally {
    removendoClasse.value = false;
  }
}

function fecharModal() {
  // Reinicia os valores
  activeTab.value = 'subirNivel';
  opcaoSelecionada.value = 1;
  nivelEspecifico.value = null;
  novaClasseId.value = null;
  erro.value = '';
  
  // Fecha o modal
  emit('close');
}

// Carregar todas as classes disponíveis para adicionar
onMounted(async () => {
  if (props.ficha?.id) {
    try {
      // Buscar apenas classes que o personagem ainda não possui
      const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id);
      todasClasses.value = classes;
    } catch (error) {
      console.error('Erro ao carregar classes disponíveis:', error);
    }
  }
});

// Recarregar classes quando o modal for aberto
watch(() => props.isOpen, async (novoValor) => {
  if (novoValor && props.ficha?.id) {
    try {
      const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id);
      todasClasses.value = classes;
    } catch (error) {
      console.error('Erro ao carregar classes disponíveis:', error);
    }
  }
});
</script>

<style scoped>
.tab-content {
  padding: 1rem 0;
}

.modal-content {
  width: 95%;
  max-width: 500px;
}
</style>
