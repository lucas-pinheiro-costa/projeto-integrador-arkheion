<template>
  <div class="habilidade-item box mt-4">
    <div class="habilidade-cabecalho">
      <div class="habilidade-titulo">
        <h4 class="title is-5">{{ habilidade.nome }}</h4>
        <span class="tag ml-2" :class="habilidade.ativo ? 'is-primary' : 'is-info'">
          {{ habilidade.ativo ? 'Ativa' : 'Passiva' }}
        </span>
      </div>
      <div v-if="showActionButton">
        <slot name="action-button">
          <button 
            v-if="possuiHabilidade" 
            class="button is-small is-static"
            disabled
          >
            Já adicionada
          </button>
          <button 
            v-else 
            class="button is-primary is-small" 
            @click="$emit('adicionar', habilidade)"
            :class="{'is-loading': isLoading}"
          >
            Adicionar
          </button>
        </slot>
      </div>
    </div>

    <div class="habilidade-origem mb-3" v-html="origemFormatada"></div>
    
    <!-- Descrição da habilidade (mostra/oculta conforme estado) -->
    <div v-if="mostrarDescricao" class="habilidade-descricao mt-4">
      <h5 class="title is-6">Descrição:</h5>
      <p class="notification is-light">
        {{ habilidade.descricao || 'Nenhuma descrição disponível para esta habilidade.' }}
      </p>
    </div>
    
    <div class="level" style="margin-top: 10px;">
      <div class="level-left">
        <slot name="botao-esquerda">
          <!-- Espaço para o botão à esquerda (ex: Excluir) -->
        </slot>
      </div>
      <div class="level-right">
        <button 
          class="button is-small is-dark"
          @click="$emit('toggle-descricao', habilidade.id)"
        >
          <span>{{ mostrarDescricao ? 'Ocultar descrição' : 'Mostrar descrição' }}</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue';

const props = defineProps({
  habilidade: {
    type: Object,
    required: true
  },
  mostrarDescricao: {
    type: Boolean,
    default: false
  },
  possuiHabilidade: {
    type: Boolean,
    default: false
  },
  isLoading: {
    type: Boolean,
    default: false
  },
  showActionButton: {
    type: Boolean,
    default: true
  },
  ficha: {
    type: Object,
    default: null
  }
});

const emit = defineEmits(['toggle-descricao', 'adicionar', 'remover']);

// Calcula a origem formatada com categoria e nome
const origemFormatada = computed(() => {
  const h = props.habilidade;
  console.log('Estrutura da habilidade:', JSON.stringify(h, null, 2));
  let tipoOrigem = '';
  let nomeEspecifico = '';
  
  // Define o tipo da origem (categoria)
  if (h.origem === 'rc') {
    tipoOrigem = 'Raça';
  } else if (h.origem === 'or') {
    tipoOrigem = 'Origem';
  } else if (h.origem === 'cl') {
    tipoOrigem = 'Classe';
  } else if (h.origem) {
    tipoOrigem = getOrigemDisplay(h.origem);
  } else {
    tipoOrigem = 'Origem';
  }
  
  // Define o nome específico
  // Para raças
  if (h.origem === 'rc') {
    // Tenta diferentes formatos para obter o nome da raça
    if (typeof h.raca_pers === 'object' && h.raca_pers && h.raca_pers.nome) {
      nomeEspecifico = h.raca_pers.nome;
    } else if (h.raca_nome) {
      nomeEspecifico = h.raca_nome;
    } else if (props.ficha?.racas && h.raca_pers) {
      // Tenta encontrar a raça pelo ID
      const racaId = typeof h.raca_pers === 'number' ? h.raca_pers : h.raca_id;
      const racaEncontrada = props.ficha.racas.find((r: any) => r.id === racaId);
      if (racaEncontrada && racaEncontrada.nome) {
        nomeEspecifico = racaEncontrada.nome;
      } else {
        nomeEspecifico = `Raça ID: ${racaId}`;
      }
    } else {
      nomeEspecifico = 'Raça não especificada';
    }
  } 
  // Para origens
  else if (h.origem === 'or') {
    if (typeof h.origem_pers === 'object' && h.origem_pers && h.origem_pers.nome) {
      nomeEspecifico = h.origem_pers.nome;
    } else if (h.origem_nome) {
      nomeEspecifico = h.origem_nome;
    } else if (props.ficha?.origens && h.origem_pers) {
      const origemId = typeof h.origem_pers === 'number' ? h.origem_pers : h.origem_id;
      const origemEncontrada = props.ficha.origens.find((o: any) => o.id === origemId);
      if (origemEncontrada && origemEncontrada.nome) {
        nomeEspecifico = origemEncontrada.nome;
      } else {
        nomeEspecifico = `Origem ID: ${origemId}`;
      }
    } else {
      nomeEspecifico = 'Origem não especificada';
    }
  } 
  // Para classes
  else if (h.origem === 'cl') {
    if (typeof h.classe_pers === 'object' && h.classe_pers && h.classe_pers.nome) {
      nomeEspecifico = `${h.classe_pers.nome}${h.nivel_habilidade ? ' (Nível ' + h.nivel_habilidade + ')' : ''}`;
    } else if (h.classe_nome) {
      nomeEspecifico = `${h.classe_nome}${h.nivel_habilidade ? ' (Nível ' + h.nivel_habilidade + ')' : ''}`;
    } else if (props.ficha?.niveisClasse && (h.classe_pers || h.classe_id)) {
      const classeId = h.classe_id || (typeof h.classe_pers === 'number' ? h.classe_pers : null);
      if (classeId) {
        const classeEncontrada = props.ficha.niveisClasse.find((nc: any) => 
          nc.classe?.id === classeId
        );
        if (classeEncontrada && classeEncontrada.classe?.nome) {
          nomeEspecifico = `${classeEncontrada.classe.nome}${h.nivel_habilidade ? ' (Nível ' + h.nivel_habilidade + ')' : ''}`;
        } else {
          nomeEspecifico = `Classe ID: ${classeId}${h.nivel_habilidade ? ' (Nível ' + h.nivel_habilidade + ')' : ''}`;
        }
      } else {
        nomeEspecifico = 'Classe não especificada';
      }
    } else {
      nomeEspecifico = 'Classe não especificada';
    }
  } 
  // Para outros tipos de habilidades
  else {
    nomeEspecifico = h.origem_nome || "Desconhecido";
  }
  
  // Remover o console.log quando estiver funcionando corretamente
  console.log(`Origem formatada para ${h.nome}: ${tipoOrigem} - ${nomeEspecifico}`);
  
  // Retorna o HTML formatado: "<strong>Categoria:</strong> Nome Específico"
  return `<strong>${tipoOrigem}:</strong> ${nomeEspecifico}`;
});

// Função auxiliar para exibir o nome do tipo de origem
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
</script>

<style scoped>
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
</style>
