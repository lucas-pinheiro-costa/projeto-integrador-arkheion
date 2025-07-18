<template>
  <div>
    <!-- Secção de Resistências -->
    <div class="box">
      <strong class="title is-5">Resistências</strong>
      <div v-if="resistencias.length > 0">
        <ul>
          <li v-for="(pericia, index) in resistencias" :key="pericia?.id || index" class="mt-2">
            <article class="box py-2">
              <div class="level">
                <div class="level-left">
                  <span class="is-size-7">
                    <strong>{{ pericia?.pericia?.nome }}</strong>
                  </span>
                </div>
                <div class="level-item">
                  <input 
                    class="input is-small has-text-centered" 
                    type="number" 
                    :value="(pericia as any).valor_calculado" 
                    style="width: 50px;" 
                    readonly
                  />
                  <input 
                    class="input is-small has-text-centered ml-1" 
                    type="number" 
                    style="width: 50px;"
                    :value="(pericia as any).bonus_adicional"
                    @input="atualizarBonusInput($event, pericia)"
                  />
                </div>
                <div class="level-right">
                  <label class="checkbox">
                    <input 
                      type="checkbox" 
                      :checked="(pericia as any).treinado" 
                      @change="atualizarTreinamentoInput($event, pericia)"
                    />
                  </label>
                </div>
              </div>
            </article>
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
            <article class="box py-2">
              <div class="level">
                <div class="level-left">
                  <span class="is-size-7">
                    <strong>{{ pericia?.pericia?.nome }}</strong>
                  </span>
                </div>
                <div class="level-item">
                  <input 
                    class="input is-small has-text-centered" 
                    type="number" 
                    :value="(pericia as any).valor_calculado" 
                    style="width: 50px;" 
                    readonly
                  />
                  <input 
                    class="input is-small has-text-centered ml-1" 
                    type="number" 
                    style="width: 50px;"
                    :value="(pericia as any).bonus_adicional"
                    @input="atualizarBonusInput($event, pericia)"
                  />
                </div>
                <div class="level-right">
                  <label class="checkbox">
                    <input 
                      type="checkbox" 
                      :checked="(pericia as any).treinado" 
                      @change="atualizarTreinamentoInput($event, pericia)"
                    />
                  </label>
                </div>
              </div>
            </article>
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

function atualizarBonusInput(event: Event, pericia: any) {
  // Pega o valor do input
  const valor = parseInt((event.target as HTMLInputElement).value) || 0
  
  // Atualiza o valor no objeto
  pericia.bonus_adicional = valor
  
  // Atualiza o valor calculado localmente para feedback visual imediato
  fichaStore.calcularValorPericia(pericia)
  
  // Emite o evento para o componente pai fazer a atualização no backend
  emit('atualizarBonusPericia', pericia)
}

function atualizarTreinamentoInput(event: Event, pericia: any) {
  // Pega o estado do checkbox
  const treinado = (event.target as HTMLInputElement).checked
  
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
