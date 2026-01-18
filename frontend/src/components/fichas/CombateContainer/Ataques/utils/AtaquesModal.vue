<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue'
import { useFichaStore } from '@/stores/ficha.store'
import { fichaService } from '@/services/api.service'
import type { Ataque, Ficha } from '@/models'
import { useAuthStore } from '@/stores/auth.store'

import Modal from '@/components/modais/Modal.vue'
import AppButton from '@/components/shared/AppButton.vue'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Search, Plus, Trash2, Sword, Filter, CheckSquare } from 'lucide-vue-next'

const props = defineProps<{
  isOpen: boolean
  ficha: Ficha
}>()

const emit = defineEmits(['close', 'ataque-adicionado', 'ataque-removido'])

const fichaStore = useFichaStore()
const authStore = useAuthStore()

// --- Estado ---
const activeTab = ref<'adicionar' | 'gerenciar'>('adicionar')
const busca = ref('')
const buscaExistentes = ref('')
const ataquesDisponiveis = ref<Ataque[]>([])
const carregando = ref(false)
const mostrarFiltrosMobile = ref(false)

const filtros = ref({
  origem: '',
  tipoDano: '',
  incluirHomebrew: false
})

// --- Computed ---
const userId = computed(() => authStore.user?.id)

const ataquesDisponiveisFiltrados = computed(() => {
  let resultado = [...ataquesDisponiveis.value]

  if (busca.value) {
    const t = busca.value.toLowerCase()
    resultado = resultado.filter(a =>
      a.nome.toLowerCase().includes(t) ||
      a.descricao?.toLowerCase().includes(t)
    )
  }

  if (filtros.value.tipoDano) {
    resultado = resultado.filter(a => a.tipo_dano === filtros.value.tipoDano)
  }

  if (filtros.value.origem) {
    // Lógica de filtro de origem se necessário
  }

  if (!filtros.value.incluirHomebrew) {
    resultado = resultado.filter(a => !a.homebrew)
  } else {
    resultado = resultado.filter(a => !a.homebrew || (a.homebrew && (!userId.value || a.dono === userId.value)))
  }

  return resultado
})

const ataquesExistentesFiltrados = computed(() => {
  if (!props.ficha.ataques) return []
  let resultado = [...props.ficha.ataques]

  if (buscaExistentes.value) {
    const t = buscaExistentes.value.toLowerCase()
    resultado = resultado.filter(a =>
      a.nome.toLowerCase().includes(t) ||
      a.descricao?.toLowerCase().includes(t)
    )
  }
  return resultado
})

function ataquePertenceAoPersonagem(ataque: Ataque): boolean {
  return props.ficha.ataques?.some(a => a.id === ataque.id) || false
}

// --- Actions ---
async function carregarAtaques() {
  if (!props.ficha?.id) return

  carregando.value = true
  try {
    const params: any = {}
    if (!filtros.value.incluirHomebrew) params.homebrew = 'false'

    const response = await fichaService.buscarAtaques(params)
    ataquesDisponiveis.value = response
  } catch (error) {
    console.error('Erro ao carregar ataques:', error)
  } finally {
    carregando.value = false
  }
}

async function adicionarAtaque(ataque: Ataque) {
  try {
    await fichaService.adicionarAtaque(props.ficha.id, ataque.id)
    await fichaStore.carregarFicha(props.ficha.id)
    emit('ataque-adicionado', ataque)
  } catch (error) {
    alert('Erro ao adicionar: ' + (error as Error).message)
  }
}

async function removerAtaque(ataque: Ataque) {
  if (!confirm(`Remover "${ataque.nome}"?`)) return
  try {
    await fichaService.removerAtaque(props.ficha.id, ataque.id)
    await fichaStore.carregarFicha(props.ficha.id)
    emit('ataque-removido', ataque)
  } catch (error) {
    alert('Erro ao remover: ' + (error as Error).message)
  }
}

// --- Watchers & Hooks ---
onMounted(() => {
  if (props.isOpen) {
    carregarAtaques()
  }
})

watch(() => props.isOpen, (val) => {
  if (val) {
    carregarAtaques()
    activeTab.value = 'adicionar'
    busca.value = ''
    filtros.value = { origem: '', tipoDano: '', incluirHomebrew: false }
  }
})

watch(() => filtros.value.incluirHomebrew, () => carregarAtaques())
</script>

<template>
  <Modal
    :open="isOpen"
    @update:open="(val) => !val && $emit('close')"
    title="Gerenciar Ataques"
    description="Adicione ou remova ataques do seu personagem."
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
            Adicionar Novos
          </button>
          <button
            @click="activeTab = 'gerenciar'"
            class="flex-1 px-4 py-3 text-sm font-bold border-b-2 transition-colors text-center"
            :class="activeTab === 'gerenciar' ? 'border-primary text-primary bg-primary/5' : 'border-transparent text-muted-foreground hover:bg-muted/10'"
          >
            Gerenciar Atuais
          </button>
        </div>

        <div class="p-3 bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60 border-b">
          <div class="relative flex gap-2">
            <div class="relative flex-1">
              <Search class="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
              <Input
                v-if="activeTab === 'adicionar'"
                v-model="busca"
                placeholder="Buscar ataque..."
                class="pl-9 h-9 bg-muted/20 border-muted focus:bg-background transition-colors"
              />
              <Input
                v-else
                v-model="buscaExistentes"
                placeholder="Filtrar meus ataques..."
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

             <select v-model="filtros.tipoDano" class="h-9 w-full rounded-md border border-input bg-background px-2 py-1 text-xs sm:text-sm">
              <option value="">Todos os Tipos</option>
              <option value="imp">Impacto</option>
              <option value="per">Perfuração</option>
              <option value="cor">Corte</option>
              <option value="mag">Mágico</option>
              <option value="fog">Fogo</option>
              <option value="fri">Frio</option>
              <option value="ele">Eletricidade</option>
              <option value="aci">Ácido</option>
              <option value="ven">Veneno</option>
              <option value="men">Mental</option>
              <option value="sag">Sagrado</option>
              <option value="prof">Profano</option>
            </select>

            <select v-model="filtros.origem" class="h-9 w-full rounded-md border border-input bg-background px-2 py-1 text-xs sm:text-sm">
              <option value="">Todas as Origens</option>
              <option value="rc">Raça</option>
              <option value="cl">Classe</option>
              <option value="or">Origem</option>
              <option value="ge">Geral</option>
            </select>

             <label class="col-span-2 sm:col-span-1 flex items-center justify-center space-x-2 cursor-pointer h-9 border rounded-md bg-muted/10 hover:bg-muted/20 transition-colors">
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
            <span class="text-sm">Buscando arsenal...</span>
          </div>

          <div v-else-if="ataquesDisponiveisFiltrados.length === 0" class="text-center py-10 text-muted-foreground flex flex-col gap-2 items-center">
            <Search class="w-10 h-10 opacity-20" />
            <p>Nenhum ataque encontrado.</p>
            <AppButton v-if="!filtros.incluirHomebrew" variant="link" size="sm" @click="filtros.incluirHomebrew = true">
              Buscar em Homebrew?
            </AppButton>
          </div>

          <div
            v-else
            v-for="ataque in ataquesDisponiveisFiltrados"
            :key="ataque.id"
            class="flex flex-col p-3 rounded-lg border bg-card/50 hover:bg-card transition-all gap-2 shadow-sm animate-in fade-in duration-300"
            :class="ataquePertenceAoPersonagem(ataque) ? 'opacity-60 border-transparent bg-muted/20' : 'border-border'"
          >
            <div class="flex items-start justify-between gap-3">
              <div class="flex flex-col min-w-0">
                <span class="font-bold text-sm leading-tight">{{ ataque.nome }}</span>
                <div class="flex flex-wrap gap-1 mt-1 items-center">
                   <span class="font-mono text-xs font-bold text-primary">{{ ataque.dano }}</span>
                   <span v-if="ataque.critico" class="text-[10px] text-muted-foreground">({{ ataque.critico }})</span>
                   <Badge v-if="ataque.tipo_dano" variant="outline" class="text-[9px] h-4 px-1 rounded-sm border-muted-foreground/30 capitalize">{{ ataque.tipo_dano }}</Badge>
                   <span class="text-[10px] text-muted-foreground uppercase tracking-wider ml-1">{{ ataque.alcance || 'Curto' }}</span>
                </div>
              </div>

              <div class="shrink-0">
                 <AppButton
                  v-if="!ataquePertenceAoPersonagem(ataque)"
                  size="sm"
                  variant="outline"
                  @click="adicionarAtaque(ataque)"
                  class="h-7 px-3 text-xs"
                >
                  <Plus class="w-3 h-3 mr-1" /> Add
                </AppButton>
                <span v-else class="text-[10px] font-bold uppercase tracking-wider text-green-600 bg-green-100 dark:bg-green-900/30 dark:text-green-400 px-2 py-1 rounded border border-green-200 dark:border-green-800">
                  Adicionado
                </span>
              </div>
            </div>

            <p v-if="ataque.descricao" class="text-xs text-muted-foreground line-clamp-2 leading-relaxed mt-1">
              {{ ataque.descricao }}
            </p>
          </div>
        </div>

        <div v-else class="space-y-3 pb-8">
          <div v-if="ataquesExistentesFiltrados.length === 0" class="text-center py-10 text-muted-foreground flex flex-col gap-2 items-center">
            <Sword class="w-10 h-10 opacity-20" />
            <p>Você não possui ataques com este filtro.</p>
          </div>

          <div
            v-for="ataque in ataquesExistentesFiltrados"
            :key="ataque.id"
            class="flex items-center justify-between p-3 rounded-lg border border-border bg-card shadow-sm animate-in fade-in duration-300"
          >
            <div class="flex items-center gap-3 overflow-hidden">
              <div class="bg-primary/10 p-2 rounded-md shrink-0 text-primary hidden sm:block">
                <Sword class="w-4 h-4" />
              </div>
              <div class="flex flex-col min-w-0">
                <span class="font-bold text-sm truncate">{{ ataque.nome }}</span>
                <span class="text-xs text-muted-foreground font-mono">{{ ataque.dano }} <span v-if="ataque.critico">/ {{ ataque.critico }}</span></span>
              </div>
            </div>

            <AppButton
              size="sm"
              variant="ghost"
              @click="removerAtaque(ataque)"
              class="text-destructive hover:bg-destructive/10 h-8 w-8 p-0 shrink-0"
            >
              <Trash2 class="w-4 h-4" />
            </AppButton>
          </div>
        </div>
      </div>

    </div>

    <template #footer>
      <AppButton @click="$emit('close')" variant="secondary" class="w-full sm:w-auto">
        Fechar
      </AppButton>
    </template>
  </Modal>
</template>
