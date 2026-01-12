<template>
  <div>
    <!-- Secção de Resistências -->
    <div class="box">
      <strong class="title is-5">Resistências</strong>
      <div v-if="resistencias.length > 0">
        <div class="pericias-grid">
          <pericia-item
            v-for="(pericia, index) in resistencias"
            :key="pericia?.id || index"
            :pericia="pericia"
            :atributos-disponiveis="atributosDisponiveis"
            @atualizar-bonus="(valor) => atualizarBonusInput(valor, pericia)"
            @atualizar-treinamento="(valor) => atualizarTreinamentoInput(valor, pericia)"
            @atualizar-atributo-chave="(atributoId) => atualizarAtributoChaveInput(atributoId, pericia)"
          />
        </div>
      </div>
      <div v-else>
        <p class="is-size-7 has-text-grey mt-2">Nenhuma resistência encontrada.</p>
      </div>
    </div>

    <!-- Secção de Outras Perícias -->
    <div class="box mt-4">
      <strong class="title is-5">Perícias</strong>
      <div v-if="outrasPericias.length > 0">
        <div class="pericias-grid">
          <pericia-item
            v-for="(pericia, index) in outrasPericias"
            :key="pericia?.id || index"
            :pericia="pericia"
            :atributos-disponiveis="atributosDisponiveis"
            @atualizar-bonus="(valor) => atualizarBonusInput(valor, pericia)"
            @atualizar-treinamento="(valor) => atualizarTreinamentoInput(valor, pericia)"
            @atualizar-atributo-chave="(atributoId) => atualizarAtributoChaveInput(atributoId, pericia)"
          />
        </div>
      </div>
      <div v-else>
        <p class="is-size-7 has-text-grey mt-2">Nenhuma outra perícia encontrada.</p>
      </div>
    </div>


  </div>
</template>

<script setup lang="ts">
import { PericiaItem } from '@/components/ficha/elementos';
import { useFichaStore } from '@/stores/ficha.store';
import { computed, onMounted, watch } from 'vue';

const fichaStore = useFichaStore()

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
  resistencias: {
    type: Array as () => Pericia[],
    default: () => []
  },
  outrasPericias: {
    type: Array as () => Pericia[],
    default: () => []
  }
})

const emit = defineEmits(['atualizarBonusPericia', 'atualizarTreinamentoPericia', 'atualizarAtributoChavePericia'])

// Computed para obter os atributos disponíveis da ficha
const atributosDisponiveis = computed(() => {
  if (!fichaStore.ficha) return []
  return (fichaStore.ficha as any)['atributos_ficha'] || []
})

function atualizarBonusInput(valor: number, pericia: Pericia) {
  // Atualiza o valor no objeto
  pericia.bonus_adicional = valor
  
  // Atualiza o valor calculado localmente para feedback visual imediato
  fichaStore.calcularValorPericia(pericia)
  
  // Emite o evento para o componente pai fazer a atualização no backend
  emit('atualizarBonusPericia', pericia)
}

function atualizarTreinamentoInput(treinado: boolean, pericia: Pericia) {
  // Atualiza o valor no objeto
  pericia.treinado = treinado
  
  // Atualiza o valor calculado localmente para feedback visual imediato
  fichaStore.calcularValorPericia(pericia)
  
  // Emite o evento para o componente pai fazer a atualização no backend
  emit('atualizarTreinamentoPericia', pericia)
}

function atualizarAtributoChaveInput(atributoId: number, pericia: Pericia) {
  // Emite o evento para o componente pai fazer a atualização no backend
  emit('atualizarAtributoChavePericia', { pericia, atributoId })
}

// Observa mudanças nas perícias para garantir que os valores calculados sejam atualizados
watch(() => props.resistencias, () => {
  // Recalcula os valores quando as resistências mudarem
  props.resistencias.forEach((pericia: any) => {
    fichaStore.calcularValorPericia(pericia)
  })
}, { deep: true })

watch(() => props.outrasPericias, () => {
  // Recalcula os valores quando as outras perícias mudarem
  props.outrasPericias.forEach((pericia: any) => {
    fichaStore.calcularValorPericia(pericia)
  })
}, { deep: true })

// Garante que os valores são calculados quando o componente for montado
onMounted(() => {
  // Recalcula todas as perícias quando o componente for montado
  fichaStore.recalcularTodasPericias()
})


</script>

<style scoped>
.pericias-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 0.75rem;
  margin-top: 0.75rem;
}

@media (max-width: 768px) {
  .pericias-grid {
    grid-template-columns: 1fr;
  }
}
</style>
