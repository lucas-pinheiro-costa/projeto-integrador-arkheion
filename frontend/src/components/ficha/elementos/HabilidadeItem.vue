<template>
  <div class="box mt-4">
    <div class="mb-3">
      <div class="columns is-mobile is-vcentered mb-0">
        <div class="column">
          <h4 class="title is-5 mb-1">{{ habilidade.nome }}</h4>
          <p class="is-size-6 has-text-grey is-italic">
            <span v-if="habilidade">{{ getOrigemDisplay() }}</span>
            <span v-else>Desconhecido</span>
          </p>
        </div>
        <div class="column is-narrow">
          <div class="field is-grouped is-grouped-multiline">
            <!-- Mostrar indicador se a habilidade for ativa -->
            <div class="control">
              <div v-if="habilidade.ativo" class="tags has-addons">
                <span class="tag is-success">Ativa</span>
              </div>
              <div v-else class="tags has-addons">
                <span class="tag is-light">Passiva</span>
              </div>
            </div>
            
            <!-- Mostrar nível da habilidade se for de classe e nível > 0 -->
            <div v-if="habilidade.origem === 'cl' && habilidade.nivel_habilidade > 0" class="control">
              <div class="tags has-addons">
                <span class="tag is-info">Nível {{ habilidade.nivel_habilidade }}</span>
              </div>
            </div>
            
            <!-- Mostrar indicador se for homebrew -->
            <div v-if="habilidade.homebrew" class="control">
              <div class="tags has-addons">
                <span class="tag is-warning">Homebrew</span>
              </div>
            </div>
            
            <!-- Mostrar indicador se a habilidade já foi adicionada -->
            <div v-if="jaAdicionada" class="control">
              <div class="tags has-addons">
                <span class="tag is-success">✓ Já adicionada</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Descrição da habilidade (mostra/oculta conforme estado) -->
    <div v-if="mostrarDescricao" class="mt-4">
      <p class="notification is-light">
        {{ habilidade.descricao || 'Nenhuma descrição disponível para esta habilidade.' }}
      </p>
    </div>
    
    <div class="level mt-4">
      <!-- Botão esquerdo (normalmente para remover habilidade) -->
      <div class="level-left">
        <slot name="botao-esquerda">
          <!-- Renderiza botão de remoção somente se showActionButton for true -->
          <button v-if="showActionButton" class="button is-small is-danger" @click="$emit('remove', habilidade)">
            <span>Remover</span>
          </button>
          <!-- Caso contrário, não mostra nada -->
          <span v-else></span>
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
import type { Ficha, Habilidade } from '@/models';

const props = defineProps({
  habilidade: {
    type: Object as () => Habilidade,
    required: true
  },
  mostrarDescricao: {
    type: Boolean,
    default: false
  },
  ficha: {
    type: Object as () => Ficha,
    default: null
  },
  showActionButton: {
    type: Boolean,
    default: true
  },
  jaAdicionada: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['toggle-descricao', 'remove', 'add']);

// Função para obter o texto da origem da habilidade
function getOrigemDisplay() {
  // Verificação de segurança para props.habilidade
  if (!props.habilidade) {
    return 'Desconhecido';
  }

  // Log para debugging - remova em produção
  console.log('Habilidade para exibir origem:', props.habilidade);

  // Mapeamento das origens para texto legível
  const origens = {
    'rc': 'Raça',
    'or': 'Origem',
    'cl': 'Classe',
    'ge': 'Geral',
    'de': 'Destino',
    'to': 'Tormenta',
    'ou': 'Outro'
  };

  // Para origens genéricas, só mostra o tipo
  if (['ge', 'de', 'to', 'ou'].includes(props.habilidade.origem)) {
    return origens[props.habilidade.origem] || 'Desconhecido';
  }

  // Exibe detalhes mais específicos quando disponíveis com verificação cuidadosa
  if (props.habilidade.raca_pers && props.habilidade.raca_pers.nome) {
    return `Raça: ${props.habilidade.raca_pers.nome}`;
  } else if (props.habilidade.origem_pers && props.habilidade.origem_pers.nome) {
    return `Origem: ${props.habilidade.origem_pers.nome}`;
  } else if (props.habilidade.classe_pers && props.habilidade.classe_pers.nome) {
    return `Classe: ${props.habilidade.classe_pers.nome}`;
  } else if (props.habilidade.divindade_pers && props.habilidade.divindade_pers.nome) {
    return `Divindade: ${props.habilidade.divindade_pers.nome}`;
  } 
  
  // Se temos a string da origem, mostre apenas o tipo
  const tipoOrigem = origens[props.habilidade.origem];
  if (tipoOrigem) {
    // Se for raça, classe ou origem, adicione ": (nome da raça/classe/origem)" se disponível
    if (props.habilidade.origem === 'rc' && props.ficha?.racas?.[0]?.nome) {
      return `Raça: ${props.ficha.racas[0].nome}`;
    } else if (props.habilidade.origem === 'or' && props.ficha?.origens?.[0]?.nome) {
      return `Origem: ${props.ficha.origens[0].nome}`;
    } else if (props.habilidade.origem === 'cl' && props.ficha?.niveisClasse?.[0]?.classe?.nome) {
      return `Classe: ${props.ficha.niveisClasse[0].classe.nome}`;
    }
    return tipoOrigem;
  }
  
  return 'Desconhecido';
}
</script>
