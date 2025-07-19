<template>
  <div>
    <!-- Secção de Resistências -->
    <div class="box">
      <strong class="title is-5">Resistências</strong>
      <div v-if="resistencias.length > 0">
        <ul>
          <li v-for="(pericia, index) in resistencias" :key="pericia?.id || index" class="mt-2">
            <pericia-item
              :pericia="pericia"
              @atualizar-bonus="(valor) => atualizarBonusInput(valor, pericia)"
              @atualizar-treinamento="(valor) => atualizarTreinamentoInput(valor, pericia)"
            />
          </li>
        </ul>
      </div>
      <div v-else>
        <p class="is-size-7 has-text-grey mt-2">Nenhuma resistência encontrada.</p>
      </div>
    </div>

    <!-- Secção de Outras Perícias -->
    <div class="box mt-4">
      <strong class="title is-5">Perícias</strong>
      <div v-if="outrasPericias.length > 0">
        <ul>
          <li v-for="(pericia, index) in outrasPericias" :key="pericia?.id || index" class="mt-2">
            <pericia-item
              :pericia="pericia"
              @atualizar-bonus="(valor) => atualizarBonusInput(valor, pericia)"
              @atualizar-treinamento="(valor) => atualizarTreinamentoInput(valor, pericia)"
            />
          </li>
        </ul>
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
import { onMounted, watch } from 'vue';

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

const emit = defineEmits(['atualizarBonusPericia', 'atualizarTreinamentoPericia'])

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
/* Lista sem pontos */
ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

li {
  margin-bottom: 0.5rem;
}

.level-item input {
  border-radius: 4px;
}
</style>
