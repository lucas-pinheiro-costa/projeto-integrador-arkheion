<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue'
import { useFichaStore } from '@/stores/ficha.store'
import { fichaService } from '@/services/api.service'
import type { Habilidade, Ficha } from '@/models'
import { useAuthStore } from '@/stores/auth.store'

import Modal from '@/components/modais/Modal.vue'
import AppButton from '@/components/shared/AppButton.vue'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Search, Plus, Trash2, Sparkles, Filter, CheckSquare } from 'lucide-vue-next'

const props = defineProps<{
  isOpen: boolean
  ficha: Ficha
}>()

const emit = defineEmits(['close', 'habilidade-adicionada', 'habilidade-removida'])

const fichaStore = useFichaStore()
const authStore = useAuthStore()

// Estado
const activeTab = ref<'adicionar' | 'gerenciar'>('adicionar')
const carregando = ref(false)
const habilidadesDisponiveis = ref<Habilidade[]>([])
const busca = ref('')
const buscaExistentes = ref('')
const mostrarFiltrosMobile = ref(false)

// Filtros
const filtros = ref({
  origem: '',
  especifico: '',
  incluirHomebrew: false
})

const racasDisponiveis = ref<any[]>([])
const origensDisponiveis = ref<any[]>([])
const classesDisponiveis = ref<any[]>([])

const userId = computed(() => authStore.user?.id)

// Opções dinâmicas para o segundo select
const opcoesEspecificas = computed(() => {
  if (filtros.value.origem === 'rc') return racasDisponiveis.value
  if (filtros.value.origem === 'or') return origensDisponiveis.value
  if (filtros.value.origem === 'cl') return classesDisponiveis.value
  return []
})

// --- Filtragem da Lista de Adicionar ---
const habilidadesDisponiveisFiltradas = computed(() => {
  let resultado = [...habilidadesDisponiveis.value]

  // Busca textual
  if (busca.value) {
    const t = busca.value.toLowerCase()
    resultado = resultado.filter(h =>
      h.nome.toLowerCase().includes(t) ||
      (h.descricao && h.descricao.toLowerCase().includes(t))
    )
  }

  // Filtro por Origem Principal
  if (filtros.value.origem) {
    resultado = resultado.filter(h => h.origem === filtros.value.origem)

    // Filtro Específico (Ex: qual raça?)
    if (filtros.value.especifico) {
      const idEsp = Number(filtros.value.especifico)
      if (filtros.value.origem === 'rc') resultado = resultado.filter(h => h.raca_pers?.id === idEsp)
      if (filtros.value.origem === 'or') resultado = resultado.filter(h => h.origem_pers?.id === idEsp)
      if (filtros.value.origem === 'cl') resultado = resultado.filter(h => h.classe_pers?.id === idEsp)
    }
  }

  // Filtro Homebrew
  if (!filtros.value.incluirHomebrew) {
    resultado = resultado.filter(h => !h.homebrew)
  } else {
    // Mostra homebrew público ou do próprio usuário
    resultado = resultado.filter(h => !h.homebrew || (h.homebrew && (!userId.value || h.dono === userId.value)))
  }

  return resultado
})

// --- Filtragem da Lista de Gerenciar ---
const habilidadesExistentesFiltradas = computed(() => {
  if (!props.ficha.habilidades) return []
  let resultado = [...props.ficha.habilidades]

  if (buscaExistentes.value) {
    const t = buscaExistentes.value.toLowerCase()
    resultado = resultado.filter(h =>
      h.nome.toLowerCase().includes(t) ||
      (h.descricao && h.descricao.toLowerCase().includes(t))
    )
  }
  return resultado
})

function habilidadePertenceAoPersonagem(habilidade: Habilidade): boolean {
  return props.ficha.habilidades?.some(h => h.id === habilidade.id) || false
}

// Extrai listas únicas para popular os selects
function extrairOpcoesFiltro() {
  const racasMap = new Map()
  const origensMap = new Map()
  const classesMap = new Map()

  habilidadesDisponiveis.value.forEach((h: any) => {
    if (h.origem === 'rc' && h.raca_pers) racasMap.set(h.raca_pers.id, h.raca_pers)
    if (h.origem === 'or' && h.origem_pers) origensMap.set(h.origem_pers.id, h.origem_pers)
    if (h.origem === 'cl' && h.classe_pers) classesMap.set(h.classe_pers.id, h.classe_pers)
  })

  racasDisponiveis.value = Array.from(racasMap.values())
  origensDisponiveis.value = Array.from(origensMap.values())
  classesDisponiveis.value = Array.from(classesMap.values())
}

// --- API Calls ---
async function carregarHabilidades() {
  if (!props.ficha?.id) return

  carregando.value = true
  try {
    // Busca todas as habilidades disponíveis para o personagem
    const resultado = await fichaService.buscarHabilidadesDisponiveis(props.ficha.id, "", { incluirTodasHabilidades: true })
    habilidadesDisponiveis.value = resultado || []
    extrairOpcoesFiltro()

    if (resultado.length === 0) {
      console.warn("API retornou lista vazia de habilidades.")
    }
  } catch (error) {
    console.error("Erro ao carregar habilidades:", error)
  } finally {
    carregando.value = false
  }
}

async function adicionarHabilidade(habilidade: Habilidade) {
  try {
    await fichaService.adicionarHabilidade(props.ficha.id, habilidade.id)
    await fichaStore.carregarFicha(props.ficha.id)
    emit('habilidade-adicionada', habilidade.id)
  } catch (error) {
    alert('Erro: ' + (error as Error).message)
  }
}

async function removerHabilidade(habilidade: Habilidade) {
  if (!confirm(`Remover "${habilidade.nome}"?`)) return
  try {
    await fichaService.removerHabilidade(props.ficha.id, habilidade.id)
    await fichaStore.carregarFicha(props.ficha.id)
    emit('habilidade-removida', habilidade.id)
  } catch (error) {
    alert('Erro: ' + (error as Error).message)
  }
}

// --- Lifecycle & Watchers ---

// Garante carregamento inicial ao montar
onMounted(() => {
  if (props.isOpen && props.ficha?.id) {
    carregarHabilidades()
  }
})

// Recarrega se o ID da ficha mudar (ex: troca de personagem) ou se o modal abrir
watch(() => props.ficha.id, (newId) => {
  if (props.isOpen && newId) carregarHabilidades()
})

watch(() => props.isOpen, (val) => {
  if (val) {
    carregarHabilidades()
    activeTab.value = 'adicionar'
    busca.value = ''
    filtros.value = { origem: '', especifico: '', incluirHomebrew: false }
  }
})

// Limpa subfiltro ao trocar origem
watch(() => filtros.value.origem, () => {
  filtros.value.especifico = ''
})
</script>

<template>
  <Modal
    :open="isOpen"
    @update:open="(val) => !val && $emit('close')"
    title="Gerenciar Habilidades"
    description="Organize seus poderes."
    max-width="sm:max-w-4xl"
  >
    <div class="-mx-6 -mt-4 pb-6 relative h-[70vh] sm:h-[60vh] flex flex-col">

      <div class="sticky top-0 z-20 bg-background border-b shadow-sm shrink-0">

        <div class="flex">
          <button
            @click="activeTab = 'adicionar'"
            class="flex-1 px-4 py-3 text-sm font-bold border-b-2 transition-colors text-center"
            :class="activeTab === 'adicionar' ? 'border-primary text-primary bg-primary/5' : 'border-transparent text-muted-foreground hover:bg-muted/10'"
          >
            Adicionar
          </button>
          <button
            @click="activeTab = 'gerenciar'"
            class="flex-1 px-4 py-3 text-sm font-bold border-b-2 transition-colors text-center"
            :class="activeTab === 'gerenciar' ? 'border-primary text-primary bg-primary/5' : 'border-transparent text-muted-foreground hover:bg-muted/10'"
          >
            Gerenciar
          </button>
        </div>

        <div class="p-3 bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60 border-b">
          <div class="relative flex gap-2">
            <div class="relative flex-1">
              <Search class="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
              <Input
                v-if="activeTab === 'adicionar'"
                v-model="busca"
                placeholder="Buscar novas..."
                class="pl-9 h-9 bg-muted/20 border-muted focus:bg-background transition-colors"
              />
              <Input
                v-else
                v-model="buscaExistentes"
                placeholder="Filtrar atuais..."
                class="pl-9 h-9 bg-muted/20 border-muted focus:bg-background transition-colors"
              />
            </div>

            <AppButton
              v-if="activeTab === 'adicionar'"
              variant="outline"
              size="icon"
              class="h-9 w-9 shrink-0"
              :class="mostrarFiltrosMobile ? 'bg-primary text-primary-foreground hover:bg-primary/90' : ''"
              @click="mostrarFiltrosMobile = !mostrarFiltrosMobile"
              title="Filtrar"
            >
              <Filter class="w-4 h-4" />
            </AppButton>
          </div>

          <div v-if="activeTab === 'adicionar' && mostrarFiltrosMobile" class="mt-3 grid grid-cols-2 sm:grid-cols-3 gap-2 animate-in slide-in-from-top-2 duration-200">

             <select v-model="filtros.origem" class="h-9 w-full rounded-md border border-input bg-background px-2 py-1 text-xs sm:text-sm">
              <option value="">Todas Origens</option>
              <option value="rc">Raça</option>
              <option value="cl">Classe</option>
              <option value="or">Origem</option>
              <option value="ge">Geral</option>
              <option value="to">Tormenta</option>
            </select>

            <select
              v-if="['rc', 'or', 'cl'].includes(filtros.origem)"
              v-model="filtros.especifico"
              class="h-9 w-full rounded-md border border-input bg-background px-2 py-1 text-xs sm:text-sm"
            >
              <option value="">Filtrar...</option>
              <option v-for="op in opcoesEspecificas" :key="op.id" :value="op.id">{{ op.nome }}</option>
            </select>
            <div v-else class="hidden sm:block"></div> <label class="col-span-2 sm:col-span-1 flex items-center justify-center space-x-2 cursor-pointer h-9 border rounded-md bg-muted/10 hover:bg-muted/20 transition-colors">
              <input type="checkbox" v-model="filtros.incluirHomebrew" class="accent-primary h-4 w-4 rounded" />
              <span class="text-xs font-bold uppercase flex items-center gap-1">
                <CheckSquare class="w-3 h-3" v-if="filtros.incluirHomebrew"/>
                Homebrew
              </span>
            </label>
          </div>
        </div>
      </div>

      <div class="flex-1 overflow-y-auto custom-scrollbar px-6 py-4">

        <div v-if="activeTab === 'adicionar'" class="space-y-3 pb-8">

          <div v-if="carregando" class="flex flex-col items-center justify-center py-10 gap-2 text-muted-foreground">
            <div class="animate-spin h-8 w-8 border-4 border-primary border-t-transparent rounded-full"></div>
            <span class="text-sm">Carregando grimório...</span>
          </div>

          <div v-else-if="habilidadesDisponiveisFiltradas.length === 0" class="text-center py-10 text-muted-foreground flex flex-col gap-2 items-center">
            <Search class="w-10 h-10 opacity-20" />
            <p>Nenhuma habilidade encontrada.</p>
            <AppButton v-if="!filtros.incluirHomebrew" variant="link" size="sm" @click="filtros.incluirHomebrew = true">
              Buscar em Homebrew?
            </AppButton>
          </div>

          <div
            v-else
            v-for="habilidade in habilidadesDisponiveisFiltradas"
            :key="habilidade.id"
            class="flex flex-col p-3 rounded-lg border bg-card/50 hover:bg-card transition-all gap-2 shadow-sm animate-in fade-in duration-300"
            :class="habilidadePertenceAoPersonagem(habilidade) ? 'opacity-60 border-transparent bg-muted/20' : 'border-border'"
          >
            <div class="flex items-start justify-between gap-3">
              <div class="flex flex-col min-w-0">
                <span class="font-bold text-sm leading-tight">{{ habilidade.nome }}</span>
                <div class="flex flex-wrap gap-1 mt-1">
                   <Badge v-if="habilidade.origem" variant="secondary" class="text-[9px] h-4 px-1 rounded-sm">{{ habilidade.origem.toUpperCase() }}</Badge>
                   <Badge v-if="habilidade.custo_pm" variant="outline" class="text-[9px] h-4 px-1 rounded-sm border-blue-500/30 text-blue-500">{{ habilidade.custo_pm }} PM</Badge>
                </div>
              </div>

              <div class="shrink-0">
                 <AppButton
                  v-if="!habilidadePertenceAoPersonagem(habilidade)"
                  size="sm"
                  variant="outline"
                  @click="adicionarHabilidade(habilidade)"
                  class="h-7 px-3 text-xs"
                >
                  <Plus class="w-3 h-3 mr-1" /> Add
                </AppButton>
                <span v-else class="text-[10px] font-bold uppercase tracking-wider text-green-600 bg-green-100 dark:bg-green-900/30 dark:text-green-400 px-2 py-1 rounded border border-green-200 dark:border-green-800">
                  Adicionado
                </span>
              </div>
            </div>

            <p class="text-xs text-muted-foreground line-clamp-2 leading-relaxed">
              {{ habilidade.descricao }}
            </p>
          </div>
        </div>

        <div v-else class="space-y-3 pb-8">
          <div v-if="habilidadesExistentesFiltradas.length === 0" class="text-center py-10 text-muted-foreground flex flex-col gap-2 items-center">
            <Sparkles class="w-10 h-10 opacity-20" />
            <p>Nenhuma habilidade correspondente.</p>
          </div>

          <div
            v-for="habilidade in habilidadesExistentesFiltradas"
            :key="habilidade.id"
            class="flex items-center justify-between p-3 rounded-lg border border-border bg-card shadow-sm animate-in fade-in duration-300"
          >
            <div class="flex items-center gap-3 overflow-hidden">
              <div class="bg-primary/10 p-2 rounded-md shrink-0 text-primary hidden sm:block">
                <Sparkles class="w-4 h-4" />
              </div>
              <div class="flex flex-col min-w-0">
                <span class="font-bold text-sm truncate">{{ habilidade.nome }}</span>
                <span class="text-[10px] uppercase text-muted-foreground font-bold">{{ habilidade.origem }}</span>
              </div>
            </div>

            <AppButton
              size="sm"
              variant="ghost"
              @click="removerHabilidade(habilidade)"
              class="text-destructive hover:bg-destructive/10 h-8 w-8 p-0 shrink-0"
            >
              <Trash2 class="w-4 h-4" />
            </AppButton>
          </div>
        </div>

      </div>

    </div>

    <template #footer>
      <AppButton @click="$emit('close')" variant="secondary" class="w-full">
        Concluir
      </AppButton>
    </template>
  </Modal>
</template>
