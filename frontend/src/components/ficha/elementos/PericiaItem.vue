<template>
  <article class="box py-2">
    <div class="level">
      <div class="level-left">
        <span class="is-size-7">
          <strong>{{ getNomeCompleto() }}</strong>
        </span>
      </div>
      <div class="level-item">
        <input 
          class="input is-small has-text-centered" 
          type="number" 
          :value="pericia.valor_calculado" 
          style="width: 50px;" 
          readonly
        />
        <input 
          class="input is-small has-text-centered ml-1" 
          type="number" 
          style="width: 50px;"
          :value="pericia.bonus_adicional"
          @input="atualizarBonus"
        />
      </div>
      <div class="level-right">
        <label class="checkbox">
          <input 
            type="checkbox" 
            :checked="pericia.treinado" 
            @change="atualizarTreinamento"
          />
        </label>
      </div>
    </div>
  </article>
</template>

<script setup lang="ts">
interface Pericia {
  id: number;
  pericia: {
    nome: string;
    [key: string]: any;
  };
  treinado: boolean;
  bonus_adicional: number;
  valor_calculado?: number;
  [key: string]: any;
}

const props = defineProps({
  pericia: {
    type: Object as () => Pericia,
    required: true
  }
});

const emit = defineEmits(['atualizar-bonus', 'atualizar-treinamento']);

// Mapeamento de abreviações para nomes completos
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
  // Se tivermos um objeto pericia com propriedade nome
  if (props.pericia?.pericia?.nome) {
    // Verificar se existe um nome completo no mapeamento
    const nomeCompleto = NOMES_PERICIAS[props.pericia.pericia.nome];
    if (nomeCompleto) {
      return nomeCompleto;
    }
    
    // Se não encontrarmos no mapeamento, verificamos se há um método get_nome_display
    if (props.pericia.pericia.get_nome_display) {
      return props.pericia.pericia.get_nome_display();
    }
    
    // Se não tiver o método get_nome_display, retorna o nome como está
    return props.pericia.pericia.nome;
  }
  
  return 'Desconhecido';
}

function atualizarBonus(event: Event) {
  // Pega o valor do input
  const valor = parseInt((event.target as HTMLInputElement).value) || 0;
  
  // Emite o evento para o componente pai fazer a atualização
  emit('atualizar-bonus', valor);
}

function atualizarTreinamento(event: Event) {
  // Pega o estado do checkbox
  const treinado = (event.target as HTMLInputElement).checked;
  
  // Emite o evento para o componente pai fazer a atualização
  emit('atualizar-treinamento', treinado);
}
</script>
