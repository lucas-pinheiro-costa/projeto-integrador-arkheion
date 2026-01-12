<template>
  <div class="box">
    <!-- Cabeçalho do Personagem -->
    <div class="level">
      <div class="level-left">
        <strong class="title is-5">{{ ficha.nome }} - Nível {{ ficha.nivel }}</strong>
      </div>
      <div class="level-right">
        <button class="button is-primary is-small" @click="modalNivelAberto = true">
          Subir de Nível
        </button>
      </div>
    </div>
    
    <!-- Modal de Subir de Nível -->
    <SubirNivelModal 
      :is-open="modalNivelAberto" 
      :ficha="ficha as any"
      @close="fecharModalNivel"
      @nivel-atualizado="handleNivelAtualizado"
    />
    
    <!-- Informações Básicas -->
    <ul>
      <li>
        <strong>Raça: </strong>
        <span v-if="ficha.racas.length > 0">{{ ficha.racas[0].nome }}</span>
        <span v-else>Não definida</span>
      </li>
      <li>
        <strong>Origem: </strong>
        <span v-if="ficha.origens.length > 0">{{ ficha.origens[0].nome }}</span>
        <span v-else>Não definida</span>
      </li>
      <li>
        <strong>Classe(s): </strong>
        <span v-if="classesDoPersonagem.length > 0">
          <span v-for="(nc, index) in classesDoPersonagem" :key="nc.id">
            {{ nc.classe?.nome }} (Nível: {{ nc.nivel }})
            {{ index < classesDoPersonagem.length - 1 ? ', ' : '' }}
          </span>
        </span>
        <span v-else>Nenhuma</span>
      </li>
      <li>
        <strong>Divindade: </strong>
        {{ ficha.divindade?.nome || 'Nenhuma' }}
      </li>
    </ul>
    <hr>

    <!-- Atributos -->
    <div class="level">
      <div class="level-left">
        <strong class="title is-6">Atributos:</strong>
      </div>
    </div>

    <div v-if="ficha && (ficha as any)['atributos_ficha']?.length > 0">
      <div class="columns mt-1 is-multiline">
        <div 
          class="column is-one-third has-text-centered" 
          v-for="attr in (ficha as any)['atributos_ficha']" 
          :key="attr.id"
        >
          <div class="box" :title="`Valor do atributo ${attr.atributo?.nome?.toUpperCase()}`">
            <span><strong>{{ attr.atributo?.nome?.toUpperCase() }}</strong></span>
            <input 
              class="input has-text-centered" 
              type="number" 
              :value="attr.valor"
              @input="atualizarAtributo(attr, ($event.target as HTMLInputElement).value)"
              :title="`Modificar ${attr.atributo?.nome?.toUpperCase()}`"
            >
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
      <strong title="Pontos de Vida do personagem">Vida</strong>
      <div class="custom-bar-red">
        <button @click="alterarValor('vida_atual', -5)" title="Remover 5 pontos de vida">&laquo;</button>
        <button @click="alterarValor('vida_atual', -1)" title="Remover 1 ponto de vida">&lsaquo;</button>
        
        <input 
          class="input is-transparent" 
          type="number" 
          v-model.number="vida"
          @input="emitSalvarRecursos"
          title="Vida atual do personagem"
        />
            
        <p class="mx-2">/</p>
        <input 
          class="input is-transparent" 
          type="number" 
          :value="vidaMaxima" 
          readonly
          title="Vida máxima do personagem"
        />
        <button @click="alterarValor('vida_atual', 1)" title="Adicionar 1 ponto de vida">&rsaquo;</button>
        <button @click="alterarValor('vida_atual', 5)" title="Adicionar 5 pontos de vida">&raquo;</button>
      </div>
    </div>
    
    <!-- Barra de Mana -->
    <div class="column has-text-centered">
      <strong title="Pontos de Mana do personagem">Mana</strong>
      <div class="custom-bar-blue">
        <button @click="alterarValor('mana_atual', -5)" title="Remover 5 pontos de mana">&laquo;</button>
        <button @click="alterarValor('mana_atual', -1)" title="Remover 1 ponto de mana">&lsaquo;</button>
        
        <input 
          class="input is-transparent" 
          type="number" 
          v-model.number="mana"
          @input="emitSalvarRecursos"
          title="Mana atual do personagem"
        />
            
        <p class="mx-2">/</p>
        <input 
          class="input is-transparent" 
          type="number" 
          :value="manaMaxima" 
          readonly
          title="Mana máxima do personagem"
        />
        <button @click="alterarValor('mana_atual', 1)" title="Adicionar 1 ponto de mana">&rsaquo;</button>
        <button @click="alterarValor('mana_atual', 5)" title="Adicionar 5 pontos de mana">&raquo;</button>
      </div>
    </div>
    
    <!-- CA e CD -->
    <div class="columns mt-3">
      <div class="column is-half has-text-centered">
        <div class="box">
          <strong title="Classe de Armadura">CA</strong>
          <input 
            class="input is-large has-text-centered" 
            type="number" 
            :value="ficha.ca" 
            @input="atualizarCA(($event.target as HTMLInputElement).value)"
            title="Modificar Classe de Armadura"
          />
        </div>
      </div>
      <div class="column is-half has-text-centered">
        <div class="box">
          <strong title="Classe de Dificuldade">CD</strong>
          <input 
            class="input is-large has-text-centered" 
            type="number" 
            :value="ficha.cd" 
            @input="atualizarCD(($event.target as HTMLInputElement).value)"
            title="Modificar Classe de Dificuldade"
          />
        </div>
      </div>
    </div>

    <hr>
    
    <!-- Outros Status -->
    <strong class="title is-6">Outros:</strong>
    <div class="columns">
      <div class="column is-half">
        <strong title="Deslocamento do personagem em metros">Deslocamento</strong>
        <input 
          class="input is-small" 
          type="text" 
          :value="ficha.deslocamento" 
          readonly
          title="Distância que o personagem pode se mover por turno"
        />
      </div>
      <div class="column is-half">
        <strong title="Tamanho físico do personagem">Tamanho</strong>
        <input 
          class="input is-small" 
          type="text" 
          :value="ficha.tamanho" 
          readonly
          title="Categoria de tamanho do personagem (Pequeno, Médio, Grande, etc.)"
        />
      </div>
    </div>
    
    <!-- Proficiências -->
    <div class="columns">
      <div class="column is-full">
        <strong title="Proficiências de armas, armaduras e ferramentas">Proficiências</strong>
        <textarea 
          class="textarea is-small" 
          type="text" 
          placeholder="Proficiências do personagem..." 
          readonly
          title="Lista de proficiências adquiridas pelas classes do personagem"
        >{{ classesDoPersonagem.map((c: any) => c.classe?.proficiencia || '').join(', ') }}</textarea>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { fichaService } from '@/services/api.service'
import { computed, onMounted, ref, watch } from 'vue'
import SubirNivelModal from './SubirNivelModal.vue'
import { debounce } from '@/utils/debounce'
import { useFichaStore } from '@/stores/ficha.store'

// Estado para controlar o modal
const modalNivelAberto = ref(false)
const fichaStore = useFichaStore()

interface NivelClasse {
  id: number
  classe?: {
    nome: string
    proficiencia: string
  }
  nivel: number
}

const props = defineProps({
  ficha: {
    type: Object,
    required: true
  },
  classesDoPersonagem: {
    type: Array as () => NivelClasse[],
    default: () => []
  },
  vidaMaximaCalculada: {
    type: Number,
    default: 0
  },
  manaMaximaCalculada: {
    type: Number,
    default: 0
  }
})

const emit = defineEmits(['alterarValor', 'salvarRecursos'])

// Cria referências locais para vida e mana para two-way binding
const vida = ref((props.ficha as any).vida_atual)
const mana = ref((props.ficha as any).mana_atual)

// Função para fechar o modal de nível
function fecharModalNivel() {
  console.log('Fechando modal de nível')
  modalNivelAberto.value = false
}

// Função para lidar com a atualização do nível
async function handleNivelAtualizado(dados?: any) {
  console.log('Nível atualizado:', dados)
  
  // Verificar e corrigir o nível da ficha se necessário
  if (props.ficha?.id) {
    try {
      const resultado = await fichaService.atualizarNivelPelasSomas(props.ficha.id);
      if (!resultado.success && resultado.message) {
        console.warn(`Nível não foi atualizado: ${resultado.message}`);
      }
    } catch (error) {
      // Silenciamos o erro completo para evitar poluir o console
      console.warn('Não foi possível atualizar o nível da ficha');
    }
  }
  
  // Fecha o modal após receber o evento de atualização
  modalNivelAberto.value = false
  // Emite evento para garantir sincronização dos recursos
  emit('salvarRecursos')
}

// Observa mudanças na ficha para atualizar as refs locais
watch(() => props.ficha, (newVal) => {
  vida.value = (newVal as any).vida_atual
  mana.value = (newVal as any).mana_atual
}, { deep: true })

// Computed properties para facilitar o acesso
const vidaMaxima = computed(() => props.vidaMaximaCalculada)
const manaMaxima = computed(() => props.manaMaximaCalculada)

function alterarValor(campo: string, valor: number) {
  emit('alterarValor', campo, valor)
  
  // Atualiza o valor local também
  if (campo === 'vida_atual') {
    vida.value = Math.min(Math.max(0, vida.value + valor), vidaMaxima.value)
  } else if (campo === 'mana_atual') {
    mana.value = Math.min(Math.max(0, mana.value + valor), manaMaxima.value)
  }
}

function emitSalvarRecursos() {
  emit('salvarRecursos')
}

// Função para atualizar atributo com debounce
const atualizarAtributo = debounce(async (atributo: any, novoValor: string) => {
  const valor = parseInt(novoValor)
  if (isNaN(valor)) return
  
  try {
    await fichaService.atualizarAtributoFicha(props.ficha.id, atributo.id, valor)
    atributo.valor = valor
    
    // Recarrega a ficha completa do backend para atualizar todas as perícias
    await fichaStore.carregarFicha(props.ficha.id)
    
    // Recalcula todas as perícias localmente também
    fichaStore.recalcularTodasPericias()
    
    // Emite evento para notificar componente pai
    emit('salvarRecursos')
  } catch (error) {
    console.error('Erro ao atualizar atributo:', error)
    alert('Erro ao atualizar atributo. Tente novamente.')
  }
}, 1000)

// Função para atualizar CA com debounce
const atualizarCA = debounce(async (novoValor: string) => {
  const valor = parseInt(novoValor)
  if (isNaN(valor)) return
  
  try {
    await fichaService.atualizarCampoFicha(props.ficha.id, 'ca', valor)
    ;(props.ficha as any).ca = valor
  } catch (error) {
    console.error('Erro ao atualizar CA:', error)
    alert('Erro ao atualizar CA. Tente novamente.')
  }
}, 1000)

// Função para atualizar CD com debounce
const atualizarCD = debounce(async (novoValor: string) => {
  const valor = parseInt(novoValor)
  if (isNaN(valor)) return
  
  try {
    await fichaService.atualizarCampoFicha(props.ficha.id, 'cd', valor)
    ;(props.ficha as any).cd = valor
  } catch (error) {
    console.error('Erro ao atualizar CD:', error)
    alert('Erro ao atualizar CD. Tente novamente.')
  }
}, 1000)

// Verificar o nível do personagem quando o componente for montado
onMounted(async () => {
  if (props.ficha?.id) {
    try {
      const resultado = await fichaService.atualizarNivelPelasSomas(props.ficha.id);
      if (!resultado.success && resultado.message) {
        console.warn(`Nível não foi atualizado no carregamento: ${resultado.message}`);
      }
    } catch (error) {
      // Silenciamos o erro completo para evitar poluir o console
      console.warn('Não foi possível verificar/atualizar o nível do personagem');
    }
  }
})
</script>

<style scoped>
/* Estilos para os controles de vida e mana */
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
</style>
