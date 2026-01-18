<script setup lang="ts">
import { ref, computed, onMounted, watch, nextTick } from 'vue'
import { useFichaStore } from '@/stores/ficha.store'
import { fichaService } from '@/services/api.service'
import type { Classe, Ficha, NivelClasseFicha } from '@/models'

// Componentes UI
import Modal from '@/components/modais/Modal.vue'
import AppButton from '@/components/shared/AppButton.vue'
import { Badge } from '@/components/ui/badge'
import { AlertCircle, ChevronUp, Plus, Trash2, Shield, AlertTriangle } from 'lucide-vue-next'

const props = defineProps<{
  isOpen: boolean
  ficha: Ficha
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'nivelAtualizado', dados?: any): void
}>()

const fichaStore = useFichaStore()

// --- Estado ---
const activeTab = ref<'subirNivel' | 'adicionarClasse'>('subirNivel')
const loading = ref(false)
const erro = ref('')

// Estado Adicionar Classe
const novaClasseId = ref<number | null>(null)
const todasClasses = ref<Classe[]>([])

// Estado Remoção
const mostrarDialogoRemocao = ref(false)
const classeParaRemover = ref<NivelClasseFicha | null>(null)
const removendoClasse = ref(false)

// --- Computed ---

// Lógica robusta para extrair classes (mantida do seu código original)
const classesDoPersonagem = computed(() => {
  if (!props.ficha) return []

  // Tenta diferentes formatos que o backend pode retornar
  const niveisClasse = props.ficha.niveisClasse || []
  const niveisClassesAlt = (props.ficha as any).niveis_classes || []
  const niveisClasseORM = (props.ficha as any).nivelclasseficha_set || []

  const classes = niveisClasse.length > 0
    ? niveisClasse
    : (niveisClassesAlt.length > 0 ? niveisClassesAlt : niveisClasseORM)

  return classes
})

const nivelTotalCalculado = computed(() => {
  return classesDoPersonagem.value.reduce((total: number, classe: any) => {
    return total + (classe.nivel || 0)
  }, 0)
})

// --- Actions ---

async function subirNivelClasse(nivelClasse: any) {
  if (!props.ficha || !nivelClasse.classe) return

  loading.value = true
  erro.value = ''

  try {
    const response = await fichaService.subirNivelClasse(props.ficha.id, nivelClasse.classe.id)

    // Verifica habilidades automáticas
    let mensagemHabilidades = ''
    if (response.data?.habilidades_adicionadas?.length > 0) {
      const nomes = response.data.habilidades_adicionadas.map((h: any) => h.nome).join(', ')
      mensagemHabilidades = ` (+ ${response.data.habilidades_adicionadas.length} habilidades: ${nomes})`
    }

    // Tenta adicionar habilidades automáticas (backup logic)
    try {
      await fichaService.adicionarHabilidadesAutomaticamente(
        props.ficha.id,
        nivelClasse.classe.id,
        nivelClasse.nivel + 1
      )
    } catch (e) { console.warn('Erro verificação auto habilidades', e) }

    // Atualiza nível total
    try { await fichaService.atualizarNivelPelasSomas(props.ficha.id) } catch (e) {}

    // Recarrega
    await fichaStore.carregarFicha(props.ficha.id)

    emit('nivelAtualizado', {
      tipo: 'subirNivel',
      classe: nivelClasse.classe.nome,
      nivelNovo: nivelClasse.nivel + 1,
      mensagem: `A classe ${nivelClasse.classe.nome} subiu para o nível ${nivelClasse.nivel + 1}!${mensagemHabilidades}`
    })

    setTimeout(() => fecharModal(), 500)

  } catch (error: any) {
    console.error(error)
    erro.value = error.response?.data?.detail || error.message || 'Erro ao subir de nível.'
  } finally {
    loading.value = false
  }
}

async function adicionarNovaClasse() {
  if (!props.ficha || !novaClasseId.value) return

  loading.value = true
  erro.value = ''

  try {
    const response = await fichaService.adicionarClasse(props.ficha.id, novaClasseId.value)

    // Habilidades auto
    let mensagemHabilidades = ''
    if (response.data?.habilidades_adicionadas?.length > 0) {
      mensagemHabilidades = ` (+ Habilidades iniciais)`
    }

    // Backup check habilidades nível 1
    try {
      await fichaService.adicionarHabilidadesAutomaticamente(props.ficha.id, novaClasseId.value, 1)
    } catch (e) {}

    // Atualiza nível total
    try { await fichaService.atualizarNivelPelasSomas(props.ficha.id) } catch (e) {}

    await fichaStore.carregarFicha(props.ficha.id)

    const classeAdicionada = todasClasses.value.find(c => c.id === novaClasseId.value)
    const nomeClasse = classeAdicionada ? classeAdicionada.nome : 'Nova classe'

    emit('nivelAtualizado', {
      tipo: 'adicionarClasse',
      classe: nomeClasse,
      nivelNovo: 1,
      mensagem: `${nomeClasse} adicionada ao personagem!${mensagemHabilidades}`
    })

    novaClasseId.value = null
    setTimeout(() => fecharModal(), 500)

  } catch (error: any) {
    erro.value = error.response?.data?.detail || 'Erro ao adicionar classe.'
  } finally {
    loading.value = false
  }
}

function confirmarRemoverClasse(nivelClasse: any) {
  classeParaRemover.value = nivelClasse
  mostrarDialogoRemocao.value = true
}

async function removerClasse() {
  if (!props.ficha || !classeParaRemover.value?.classe) return

  removendoClasse.value = true

  try {
    await fichaService.removerClasse(props.ficha.id, classeParaRemover.value.classe.id)
    try { await fichaService.atualizarNivelPelasSomas(props.ficha.id) } catch (e) {}

    await fichaStore.carregarFicha(props.ficha.id)

    emit('nivelAtualizado', {
      tipo: 'removerClasse',
      classe: classeParaRemover.value.classe.nome,
      mensagem: `Classe ${classeParaRemover.value.classe.nome} removida.`
    })

    mostrarDialogoRemocao.value = false
    classeParaRemover.value = null
    fecharModal()
  } catch (error: any) {
    erro.value = error.response?.data?.detail || 'Erro ao remover classe.'
    mostrarDialogoRemocao.value = false
  } finally {
    removendoClasse.value = false
  }
}

function fecharModal() {
  activeTab.value = 'subirNivel'
  novaClasseId.value = null
  erro.value = ''
  mostrarDialogoRemocao.value = false
  classeParaRemover.value = null
  loading.value = false
  emit('close')
}

// Watchers e Hooks
onMounted(async () => {
  if (props.ficha?.id) {
    try {
      const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id)
      todasClasses.value = classes
    } catch (e) { console.error(e) }
  }
})

watch(() => props.isOpen, async (val) => {
  if (val && props.ficha?.id) {
    erro.value = ''
    activeTab.value = 'subirNivel'
    novaClasseId.value = null

    try {
      const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id)
      todasClasses.value = classes
    } catch (e) { console.error(e) }
  }
})
</script>

<template>
  <Modal
    :open="isOpen"
    @update:open="(val) => !val && fecharModal()"
    title="Evolução de Personagem"
    description="Gerencie os níveis e classes do seu personagem."
    max-width="sm:max-w-md"
  >
    <div class="flex flex-col gap-4 relative">

      <div class="bg-muted/30 p-3 rounded-lg border border-border flex items-center justify-between">
        <div class="flex flex-col">
          <span class="text-xs text-muted-foreground uppercase font-bold tracking-wider">Personagem</span>
          <span class="font-bold text-primary">{{ ficha?.nome }}</span>
        </div>
        <div class="flex flex-col items-end">
          <span class="text-xs text-muted-foreground uppercase font-bold tracking-wider">Nível Total</span>
          <Badge variant="outline" class="text-lg font-bold px-3 py-0.5 border-primary/30 text-primary bg-primary/5">
            {{ ficha?.nivel || nivelTotalCalculado }}
          </Badge>
        </div>
      </div>

      <div class="flex border-b border-border/50">
        <button
          @click="activeTab = 'subirNivel'"
          class="flex-1 px-4 py-2 text-sm font-bold border-b-2 transition-colors"
          :class="activeTab === 'subirNivel' ? 'border-primary text-primary' : 'border-transparent text-muted-foreground hover:text-foreground'"
        >
          Subir Nível
        </button>
        <button
          @click="activeTab = 'adicionarClasse'"
          class="flex-1 px-4 py-2 text-sm font-bold border-b-2 transition-colors"
          :class="activeTab === 'adicionarClasse' ? 'border-primary text-primary' : 'border-transparent text-muted-foreground hover:text-foreground'"
        >
          Nova Classe
        </button>
      </div>

      <div v-if="activeTab === 'subirNivel'" class="flex flex-col gap-3 min-h-[200px]">

        <div v-if="classesDoPersonagem.length === 0" class="flex flex-col items-center justify-center py-8 text-muted-foreground text-center">
          <p>Este personagem ainda não possui classes.</p>
          <AppButton variant="link" @click="activeTab = 'adicionarClasse'">
            Adicionar primeira classe
          </AppButton>
        </div>

        <div
          v-for="nc in classesDoPersonagem"
          :key="nc.id"
          class="flex items-center justify-between p-3 rounded-lg border bg-card hover:border-primary/30 transition-all shadow-sm"
        >
          <div class="flex items-center gap-3">
            <div class="bg-primary/10 p-2 rounded-md text-primary">
              <Shield class="w-5 h-5" />
            </div>
            <div class="flex flex-col">
              <span class="font-bold text-base">{{ nc.classe?.nome || 'Classe Desconhecida' }}</span>
              <span class="text-xs text-muted-foreground">Nível Atual: <strong class="text-foreground">{{ nc.nivel }}</strong></span>
            </div>
          </div>

          <div class="flex items-center gap-2">
            <AppButton
              size="sm"
              @click="subirNivelClasse(nc)"
              :disabled="loading"
              class="gap-1 h-8"
            >
              <ChevronUp class="w-4 h-4" />
              <span class="hidden sm:inline">Subir</span>
            </AppButton>

            <AppButton
              size="sm"
              variant="ghost"
              class="h-8 w-8 p-0 text-destructive hover:bg-destructive/10 hover:text-destructive"
              :disabled="loading || classesDoPersonagem.length <= 1"
              @click="confirmarRemoverClasse(nc)"
              :title="classesDoPersonagem.length <= 1 ? 'Não pode remover a única classe' : 'Remover classe'"
            >
              <Trash2 class="w-4 h-4" />
            </AppButton>
          </div>
        </div>
      </div>

      <div v-else class="flex flex-col gap-4 min-h-[200px]">
        <div class="bg-blue-50 dark:bg-blue-900/20 p-3 rounded-md border border-blue-100 dark:border-blue-800 flex gap-3 text-sm text-blue-800 dark:text-blue-300">
          <AlertCircle class="w-5 h-5 shrink-0" />
          <p>Adicionar uma nova classe fará deste um personagem <strong>Multiclasse</strong>. Certifique-se dos pré-requisitos.</p>
        </div>

        <div class="space-y-2">
          <label class="text-sm font-medium">Selecione a Classe</label>
          <div class="relative">
            <select
              v-model="novaClasseId"
              class="flex h-10 w-full items-center justify-between rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 appearance-none"
            >
              <option :value="null" disabled>Selecione...</option>
              <option v-for="classe in todasClasses" :key="classe.id" :value="classe.id">
                {{ classe.nome }}
              </option>
            </select>
            <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-2 text-gray-700 dark:text-gray-300">
              <svg class="h-4 w-4 fill-current" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><path d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z"/></svg>
            </div>
          </div>
        </div>
      </div>

      <div v-if="activeTab === 'adicionarClasse'" class="pt-2">
        <AppButton
          @click="adicionarNovaClasse"
          class="w-full gap-2"
          :disabled="!novaClasseId || loading"
        >
          <Plus class="w-4 h-4" />
          Adicionar Nível 1 em {{ todasClasses.find(c => c.id === novaClasseId)?.nome || 'Nova Classe' }}
        </AppButton>
      </div>

      <div v-if="erro" class="p-3 rounded-md bg-destructive/10 text-destructive text-sm border border-destructive/20 flex gap-2 items-start animate-in fade-in slide-in-from-bottom-2">
        <AlertTriangle class="w-4 h-4 mt-0.5 shrink-0" />
        <span>{{ erro }}</span>
      </div>

      <div v-if="mostrarDialogoRemocao" class="absolute inset-0 z-50 bg-background/95 backdrop-blur-sm flex items-center justify-center p-4 rounded-lg animate-in fade-in duration-200">
        <div class="w-full max-w-sm flex flex-col gap-4 text-center">
          <div class="mx-auto w-12 h-12 rounded-full bg-destructive/10 flex items-center justify-center text-destructive mb-2">
            <Trash2 class="w-6 h-6" />
          </div>
          <h3 class="text-lg font-bold">Remover Classe?</h3>
          <p class="text-sm text-muted-foreground">
            Tem certeza que deseja remover <strong>{{ classeParaRemover?.classe?.nome }}</strong>?
            <br>Isso removerá <strong>{{ classeParaRemover?.nivel }}</strong> níveis e poderes associados.
          </p>
          <div class="flex gap-2 mt-4">
            <AppButton variant="outline" class="flex-1" @click="mostrarDialogoRemocao = false">Cancelar</AppButton>
            <AppButton
              variant="destructive"
              class="flex-1"
              @click="removerClasse"
              :disabled="removendoClasse"
            >
              {{ removendoClasse ? 'Removendo...' : 'Sim, remover' }}
            </AppButton>
          </div>
        </div>
      </div>

    </div>
  </Modal>
</template>
