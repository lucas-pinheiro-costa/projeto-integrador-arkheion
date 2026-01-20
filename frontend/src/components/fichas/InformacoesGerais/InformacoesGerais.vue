<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { fichaService } from '@/services/api.service'
import { debounce } from '@/utils/debounce'
import { useFichaStore } from '@/stores/ficha.store'
import SubirNivelModal from './SubirNivelModal.vue'

// Importação dos Sub-componentes
import { Card, CardContent } from '@/components/ui/card'
import { Separator } from '@/components/ui/separator'
import HeaderPersonagem from './utils/HeaderPersonagem.vue'
import ResumoBasico from './utils/ResumoBasico.vue'
import AtributosGrid from './utils/AtributosGrid.vue'
import BarraRecurso from './utils/BarraRecurso.vue'
import DefesasCards from './utils/DefesasCards.vue'
import DetalhesFinais from './utils/DetalhesFinais.vue'

const fichaStore = useFichaStore()
const modalNivelAberto = ref(false)

// Props
const props = defineProps({
  ficha: { type: Object, required: true },
  classesDoPersonagem: { type: Array, default: () => [] },
  vidaMaximaCalculada: { type: Number, default: 0 },
  manaMaximaCalculada: { type: Number, default: 0 }
})

const emit = defineEmits(['alterarValor', 'salvarRecursos'])

// Estado local
const vida = ref((props.ficha as any).vida_atual)
const mana = ref((props.ficha as any).mana_atual)

// Computed
const vidaMaxima = computed(() => props.vidaMaximaCalculada)
const manaMaxima = computed(() => props.manaMaximaCalculada)
const racaNome = computed(() => props.ficha.racas?.[0]?.nome)
const origemNome = computed(() => props.ficha.origens?.[0]?.nome)
const proficienciasTexto = computed(() =>
  (props.classesDoPersonagem as any[]).map((c: any) => c.classe?.proficiencia || '').join(', ')
)

// Watchers
watch(() => props.ficha, (newVal) => {
  vida.value = (newVal as any).vida_atual
  mana.value = (newVal as any).mana_atual
}, { deep: true })

// Funções Lógicas

function emitSalvarRecursos() {
  emit('salvarRecursos')
}

// Lógica de Recursos (Vida/Mana)
function handleAlterarVida(delta: number) {
  alterarValor('vida_atual', delta)
}

function handleAlterarMana(delta: number) {
  alterarValor('mana_atual', delta)
}

function alterarValor(campo: string, valor: number) {
  emit('alterarValor', campo, valor)

  if (campo === 'vida_atual') {
    vida.value = Math.min(Math.max(0, vida.value + valor), vidaMaxima.value)
  } else if (campo === 'mana_atual') {
    mana.value = Math.min(Math.max(0, mana.value + valor), manaMaxima.value)
  }
}

// Atualização de inputs diretos de Vida/Mana
function onUpdateVida(novoValor: number) {
  vida.value = novoValor
}
function onUpdateMana(novoValor: number) {
  mana.value = novoValor
}

// Lógica de Nível
function handleNivelAtualizado() {
  if (props.ficha?.id) {
    try {
      fichaService.atualizarNivelPelasSomas(props.ficha.id);
    } catch (e) { console.warn('Erro ao atualizar nível') }
  }
  modalNivelAberto.value = false
  emit('salvarRecursos')
}

// Debounces
const atualizarAtributo = debounce(async (atributo: any, novoValor: string) => {
  const valor = parseInt(novoValor)
  if (isNaN(valor)) return
  try {
    await fichaService.atualizarAtributoFicha(props.ficha.id, atributo.id, valor)
    atributo.valor = valor
    await fichaStore.carregarFicha(props.ficha.id)
    fichaStore.recalcularTodasPericias()
    emit('salvarRecursos')
  } catch (error) { console.error('Erro ao atualizar atributo:', error) }
}, 1000)

const atualizarCA = debounce(async (novoValor: string) => {
  const valor = parseInt(novoValor)
  if (isNaN(valor)) return
  try {
    await fichaService.atualizarCampoFicha(props.ficha.id, 'ca', valor)
    ;(props.ficha as any).ca = valor
  } catch (error) { console.error(error) }
}, 1000)

const atualizarCD = debounce(async (novoValor: string) => {
  const valor = parseInt(novoValor)
  if (isNaN(valor)) return
  try {
    await fichaService.atualizarCampoFicha(props.ficha.id, 'cd', valor)
    ;(props.ficha as any).cd = valor
  } catch (error) { console.error(error) }
}, 1000)

onMounted(async () => {
  if (props.ficha?.id) {
    try { await fichaService.atualizarNivelPelasSomas(props.ficha.id); }
    catch (e) {}
  }
})
</script>

<template>
  <Card class="h-full">
    <CardContent class="p-6 space-y-6">

      <HeaderPersonagem
        :nome="ficha.nome"
        :nivel="ficha.nivel"
        @abrir-levelup="modalNivelAberto = true"
      />

      <ResumoBasico
        :raca="racaNome"
        :origem="origemNome"
        :divindade="ficha.divindade?.nome"
        :classes="(classesDoPersonagem as any[])"
      />

      <Separator />

      <AtributosGrid
        :atributos="(ficha as any)['atributos_ficha'] || []"
        @update-atributo="atualizarAtributo"
      />

      <Separator />

      <div class="space-y-4">
        <h3 class="text-lg font-semibold">Recursos</h3>

        <BarraRecurso
          tipo="vida"
          label="Vida (PV)"
          :atual="vida"
          :maximo="vidaMaxima"
          @alterar-delta="handleAlterarVida"
          @update:atual="onUpdateVida"
          @salvar="emitSalvarRecursos"
        />

        <BarraRecurso
          tipo="mana"
          label="Mana (PM)"
          :atual="mana"
          :maximo="manaMaxima"
          @alterar-delta="handleAlterarMana"
          @update:atual="onUpdateMana"
          @salvar="emitSalvarRecursos"
        />
      </div>

      <DefesasCards
        :ca="ficha.ca"
        :cd="ficha.cd"
        @update-ca="atualizarCA"
        @update-cd="atualizarCD"
      />

      <Separator />

      <DetalhesFinais
        :deslocamento="ficha.deslocamento"
        :tamanho="ficha.tamanho"
        :proficiencias="proficienciasTexto"
      />

      <SubirNivelModal
        :is-open="modalNivelAberto"
        :ficha="ficha as any"
        @close="modalNivelAberto = false"
        @nivel-atualizado="handleNivelAtualizado"
      />

    </CardContent>
  </Card>
</template>
