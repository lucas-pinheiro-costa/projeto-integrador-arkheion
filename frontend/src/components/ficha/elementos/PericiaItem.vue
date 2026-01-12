<template>
  <div>
    <!-- Card da Perícia -->
    <div class="pericia-card" @click="abrirModal">
      <div class="card-content">
        <div class="pericia-nome">{{ getNomeCompleto() }}</div>
        <div class="pericia-valor">{{ pericia.valor_calculado }}</div>
      </div>
    </div>

    <!-- Modal de Edição -->
    <div v-if="modalAberto" class="modal is-active" @click.self="fecharModal">
      <div class="modal-background" @click="fecharModal"></div>
      <div class="modal-card">
        <header class="modal-card-head">
          <p class="modal-card-title">{{ getNomeCompleto() }}</p>
          <button class="delete" aria-label="close" @click="fecharModal"></button>
        </header>
        <section class="modal-card-body">
          <div class="field">
            <label class="label">Atributo Chave</label>
            <div class="control">
              <div class="select is-fullwidth">
                <select 
                  v-model="atributoSelecionado"
                  @change="salvarAtributoChave"
                  :title="`Atributo chave`"
                >
                  <option v-for="attr in atributosDisponiveis" :key="attr.id" :value="attr.id">
                    {{ attr.atributo?.nome?.toUpperCase() }}
                  </option>
                </select>
              </div>
            </div>
          </div>

          <div class="columns">
            <div class="column">
              <div class="field">
                <label class="label">Valor Total</label>
                <div class="control">
                  <input 
                    class="input has-text-centered" 
                    type="number" 
                    :value="pericia.valor_calculado" 
                    readonly
                    title="Valor calculado"
                  />
                </div>
              </div>
            </div>

            <div class="column">
              <div class="field">
                <label class="label">Bônus Extra</label>
                <div class="control">
                  <input 
                    class="input has-text-centered" 
                    type="number" 
                    v-model.number="bonusLocal"
                    @input="salvarBonus"
                    title="Bônus adicional"
                  />
                </div>
              </div>
            </div>
          </div>

          <div class="field">
            <div class="control">
              <label class="checkbox">
                <input 
                  type="checkbox" 
                  v-model="treinadoLocal"
                  @change="salvarTreinamento"
                />
                <span class="ml-2">Treinado</span>
              </label>
            </div>
          </div>
        </section>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'

interface Pericia {
  id: number;
  pericia: {
    nome: string;
    [key: string]: any;
  };
  treinado: boolean;
  bonus_adicional: number;
  valor_calculado?: number;
  atributo_chave?: Array<{
    id: number;
    atributo?: {
      id: number;
      nome: string;
    };
    valor: number;
  }>;
  [key: string]: any;
}

const props = defineProps({
  pericia: {
    type: Object as () => Pericia,
    required: true
  },
  atributosDisponiveis: {
    type: Array as () => Array<any>,
    default: () => []
  }
});

const emit = defineEmits(['atualizar-bonus', 'atualizar-treinamento', 'atualizar-atributo-chave']);

const modalAberto = ref(false)
const atributoSelecionado = ref<number | null>(null)
const bonusLocal = ref(0)
const treinadoLocal = ref(false)

// Inicializar valores locais
watch(() => props.pericia, (newVal) => {
  bonusLocal.value = newVal.bonus_adicional || 0
  treinadoLocal.value = newVal.treinado || false
  if (newVal.atributo_chave && newVal.atributo_chave.length > 0) {
    atributoSelecionado.value = newVal.atributo_chave[0].id
  }
}, { immediate: true })

const NOMES_PERICIAS: Record<string, string> = {
  'acr': 'Acrobacia',
  'ade': 'Adestramento',
  'atl': 'Atletismo',
  'atu': 'Atuação',
  'cav': 'Cavalgar',
  'con': 'Conhecimento',
  'cur': 'Cura',
  'dip': 'Diplomacia',
  'eng': 'Enganação',
  'for': 'Fortitude',
  'fur': 'Furtividade',
  'gue': 'Guerra',
  'ini': 'Iniciativa',
  'int': 'Intimidação',
  'inu': 'Intuição',
  'inv': 'Investigação',
  'jog': 'Jogatina',
  'lad': 'Ladinagem',
  'lut': 'Luta',
  'mis': 'Misticismo',
  'nob': 'Nobreza',
  'ofi': 'Ofício',
  'per': 'Percepção',
  'pil': 'Pilotagem',
  'pon': 'Pontaria',
  'ref': 'Reflexos',
  'rel': 'Religião',
  'sob': 'Sobrevivência',
  'von': 'Vontade'
};

function getNomeCompleto() {
  if (props.pericia?.pericia?.nome) {
    const nomeCompleto = NOMES_PERICIAS[props.pericia.pericia.nome];
    if (nomeCompleto) {
      return nomeCompleto;
    }
    
    if (props.pericia.pericia.get_nome_display) {
      return props.pericia.pericia.get_nome_display();
    }
    
    return props.pericia.pericia.nome;
  }
  
  return 'Desconhecido';
}

function abrirModal() {
  modalAberto.value = true
}

function fecharModal() {
  modalAberto.value = false
}

function salvarBonus() {
  emit('atualizar-bonus', bonusLocal.value);
}

function salvarTreinamento() {
  emit('atualizar-treinamento', treinadoLocal.value);
}

function salvarAtributoChave() {
  if (atributoSelecionado.value) {
    emit('atualizar-atributo-chave', atributoSelecionado.value);
  }
}
</script>

<style scoped>
.pericia-card {
  background: white;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  padding: 1rem;
  cursor: pointer;
  transition: all 0.2s ease;
  text-align: center;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.pericia-card:hover {
  border-color: #667eea;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.15);
  transform: translateY(-2px);
}

.card-content {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.pericia-nome {
  font-size: 0.875rem;
  font-weight: 600;
  color: #363636;
  line-height: 1.2;
}

.pericia-valor {
  font-size: 1.75rem;
  font-weight: 700;
  color: #667eea;
  line-height: 1;
}

/* Modal customization */
.modal-card {
  max-width: 450px;
  border-radius: 12px;
  overflow: hidden;
}

.modal-card-head {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.modal-card-title {
  color: white;
  font-weight: 600;
}

.modal-card-head .delete {
  background-color: rgba(255, 255, 255, 0.3);
}

.modal-card-head .delete:hover {
  background-color: rgba(255, 255, 255, 0.5);
}

.modal-card-body {
  padding: 1.5rem;
}

.label {
  font-size: 0.875rem;
  font-weight: 600;
  color: #4a4a4a;
}

.checkbox {
  font-weight: 500;
  cursor: pointer;
}
</style>