<script setup lang="ts">
import { ref, onMounted, onUnmounted, computed, reactive, watch } from 'vue'
import { Raca, Origem, Divindade, Classe, Habilidade, Ataque, OrigemHabilidade } from '@/models/core.model'
import { fichaService } from '@/services/api.service'
import { useAuthStore } from '@/stores/auth.store'

// Assets & Componentes
import logomarca from '@/assets/logomarca.svg'
import logomarcaEscuro from '@/assets/logomarca_escuro.svg'
import HomebrewFormModal from '@/components/modais/HomebrewFormModal.vue'
import HomebrewCreationCard from '@/components/shared/utils/HomebrewCreationCard.vue'
import HomebrewManageCard from '@/components/shared/utils/HomebrewManageCard.vue'
import AppButton from '@/components/shared/AppButton.vue'

// Shadcn UI
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Alert, AlertTitle, AlertDescription } from '@/components/ui/alert'

// --- ESTADOS DE UI E TEMA ---
const isDark = ref(false)
const currentTab = ref('explicacao')
const filtroTipo = ref('todos')
const filtroTexto = ref('')
const carregando = ref(false)
const salvando = ref(false)

// Estados do Modal
const modalAberto = ref(false)
const tipoModalAtual = ref<string | null>(null)
const objetoEdicao = ref<any>({})

// --- DADOS ---
const meusHomebrews = reactive({
  racas: [] as Raca[],
  origens: [] as Origem[],
  divindades: [] as Divindade[],
  classes: [] as Classe[],
  habilidades: [] as Habilidade[],
  ataques: [] as Ataque[]
})

const dadosAuxiliares = reactive({
  racas: [] as Raca[],
  origens: [] as Origem[],
  divindades: [] as Divindade[],
  classes: [] as Classe[]
})

const notificacao = ref<{ tipo: 'success' | 'error', titulo: string, mensagem: string } | null>(null)

// --- STORE DE AUTENTICAÇÃO ---
const authStore = useAuthStore()
const userId = computed(() => authStore.user?.id)

// --- CONFIGURAÇÃO TEMA ---
let observer: MutationObserver | null = null
onMounted(() => {
  isDark.value = document.documentElement.classList.contains('dark')
  observer = new MutationObserver(() => {
    isDark.value = document.documentElement.classList.contains('dark')
  })
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] })

  carregarDadosAuxiliares()
  carregarMeusHomebrews()
})

watch(userId, () => {
  carregarMeusHomebrews()
})

onUnmounted(() => observer?.disconnect())

const currentLogo = computed(() => isDark.value ? logomarcaEscuro : logomarca)

// --- LÓGICA ---

function mostrarNotificacao(tipo: 'success' | 'error', titulo: string, mensagem: string) {
  notificacao.value = { tipo, titulo, mensagem }
  setTimeout(() => { notificacao.value = null }, 5000)
}

function abrirModalCriacao(tipo: string) {
  tipoModalAtual.value = tipo
  switch(tipo) {
    case 'raca': objetoEdicao.value = new Raca({ homebrew: true }); break;
    case 'origem': objetoEdicao.value = new Origem({ homebrew: true }); break;
    case 'divindade': objetoEdicao.value = new Divindade({ homebrew: true }); break;
    case 'classe': objetoEdicao.value = new Classe({ homebrew: true }); break;
    case 'habilidade': objetoEdicao.value = new Habilidade({ homebrew: true, origem: OrigemHabilidade.Geral }); break;
    case 'ataque': objetoEdicao.value = new Ataque({ homebrew: true }); break;
  }
  modalAberto.value = true
}

function editarHomebrew(item: any) {
  tipoModalAtual.value = item.tipo
  objetoEdicao.value = { ...item }
  modalAberto.value = true
}

async function salvarItem(tipo: string) {
  salvando.value = true
  try {
    const item = objetoEdicao.value
    if (!item.nome?.trim()) throw new Error('O nome é obrigatório.')

    let resultado
    switch(tipo) {
      case 'raca': resultado = await fichaService.criarRacaHomebrew(item); break;
      case 'origem': resultado = await fichaService.criarOrigemHomebrew(item); break;
      case 'divindade': resultado = await fichaService.criarDivindadeHomebrew(item); break;
      case 'classe': resultado = await fichaService.criarClasseHomebrew(item); break;
      case 'habilidade': resultado = await fichaService.criarHabilidadeHomebrew(item); break;
      case 'ataque': resultado = await fichaService.criarAtaqueHomebrew(item); break;
    }

    mostrarNotificacao('success', 'Sucesso!', `Item "${item.nome}" salvo com sucesso.`)
    modalAberto.value = false
    await carregarMeusHomebrews()

  } catch (error: any) {
    console.error(`Erro ao salvar ${tipo}:`, error)
    mostrarNotificacao('error', 'Erro', error.message || 'Falha ao salvar item.')
  } finally {
    salvando.value = false
  }
}

async function carregarMeusHomebrews() {
  if (!userId.value) {
    Object.keys(meusHomebrews).forEach(k => (meusHomebrews as any)[k] = [])
    return
  }

  carregando.value = true
  try {
    const dados = await fichaService.obterDadosCriacao()
    const filtroDono = (item: any) => item.homebrew && item.dono === userId.value

    meusHomebrews.racas = dados.racas?.filter(filtroDono) || []
    meusHomebrews.origens = dados.origens?.filter(filtroDono) || []
    meusHomebrews.divindades = dados.divindades?.filter(filtroDono) || []
    meusHomebrews.classes = dados.classes?.filter(filtroDono) || []
    meusHomebrews.habilidades = []
    meusHomebrews.ataques = []
  } catch (e) {
    console.error("Erro ao carregar homebrews:", e)
    mostrarNotificacao('error', 'Erro', 'Falha ao carregar seus homebrews.')
  } finally {
    carregando.value = false
  }
}

async function carregarDadosAuxiliares() {
  try {
    const dados = await fichaService.obterDadosCriacao()
    dadosAuxiliares.racas = dados.racas || []
    dadosAuxiliares.origens = dados.origens || []
    dadosAuxiliares.classes = dados.classes || []
    dadosAuxiliares.divindades = dados.divindades || []
  } catch (e) { console.error(e) }
}

const homebrewsFiltrados = computed(() => {
  const lista = [
    ...meusHomebrews.racas.map(i => ({ ...i, tipo: 'raca', label: 'Raça' })),
    ...meusHomebrews.origens.map(i => ({ ...i, tipo: 'origem', label: 'Origem' })),
    ...meusHomebrews.divindades.map(i => ({ ...i, tipo: 'divindade', label: 'Divindade' })),
    ...meusHomebrews.classes.map(i => ({ ...i, tipo: 'classe', label: 'Classe' })),
    ...meusHomebrews.habilidades.map(i => ({ ...i, tipo: 'habilidade', label: 'Habilidade' })),
    ...meusHomebrews.ataques.map(i => ({ ...i, tipo: 'ataque', label: 'Ataque' })),
  ]

  return lista.filter(item => {
    const matchTipo = filtroTipo.value === 'todos' || item.tipo === filtroTipo.value
    const matchTexto = !filtroTexto.value ||
      item.nome?.toLowerCase().includes(filtroTexto.value.toLowerCase()) ||
      item.descricao?.toLowerCase().includes(filtroTexto.value.toLowerCase())
    return matchTipo && matchTexto
  })
})

async function excluirHomebrew(item: any) {
  if (!item || !item.id) return
  if (!confirm(`Tem certeza que deseja excluir "${item.nome}"?`)) return

  const tipoMap: Record<string, string> = {
    'raca': 'racas', 'origem': 'origens', 'divindade': 'divindades',
    'classe': 'classes', 'habilidade': 'habilidades', 'ataque': 'ataques',
  }

  const tipoEndpoint = tipoMap[item.tipo ? item.tipo.toLowerCase() : ''];
  if (!tipoEndpoint) {
    mostrarNotificacao('error', 'Erro', `Tipo desconhecido: ${item.tipo}`)
    return
  }

  try {
    await fichaService.excluirHomebrew(tipoEndpoint, item.id)
    mostrarNotificacao('success', 'Excluído', 'Item removido com sucesso.')
    await carregarMeusHomebrews()
  } catch (e: any) {
    const msgErro = e.response?.data?.message || e.message || 'Falha ao excluir item.';
    mostrarNotificacao('error', 'Erro', msgErro)
  }
}

// RESTAURADO: Textos originais completos
const creationCards = [
  { type: 'raca', label: 'Raças', icon: 'fa-users', desc: 'Crie novas espécies jogáveis.' },
  { type: 'origem', label: 'Origens', icon: 'fa-map', desc: 'Novos backgrounds.' },
  { type: 'divindade', label: 'Divindades', icon: 'fa-hands', desc: 'Novos deuses e crenças.' },
  { type: 'classe', label: 'Classes', icon: 'fa-shield-alt', desc: 'Novas profissões.' },
  { type: 'habilidade', label: 'Habilidades', icon: 'fa-magic', desc: 'Poderes customizados.' },
  { type: 'ataque', label: 'Ataques', icon: 'fa-sword', desc: 'Técnicas de combate.' },
]
</script>

<template>
  <div class="flex flex-col min-h-screen bg-background text-foreground">

    <div
      class="relative overflow-hidden py-12 text-center shadow-md transition-colors duration-300"
      :class="isDark ? 'bg-wine-red' : 'bg-off-white'"
    >
      <div class="absolute inset-0 opacity-10 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')]"></div>
      <div class="relative z-10 container mx-auto px-4 flex flex-col items-center">
        <img :src="currentLogo" alt="Arkheion" class="h-12 drop-shadow-md" />
        <h1
          class="mt-3 text-2xl font-bold font-title tracking-wide"
          :class="isDark ? 'text-off-white' : 'text-wine-red'"
        >
          Minhas Homebrews
        </h1>
      </div>
    </div>

    <div v-if="notificacao" class="fixed top-20 left-4 right-4 md:left-auto md:right-4 z-50 md:w-full md:max-w-sm animate-in slide-in-from-top md:slide-in-from-right duration-300">
      <Alert :variant="notificacao.tipo === 'error' ? 'destructive' : 'default'"
             :class="notificacao.tipo === 'success' ? 'border-moss-green text-moss-green bg-white dark:bg-zinc-950' : ''">
        <font-awesome-icon :icon="notificacao.tipo === 'error' ? 'fa-solid fa-circle-exclamation' : 'fa-solid fa-check-circle'" />
        <AlertTitle class="ml-2">{{ notificacao.titulo }}</AlertTitle>
        <AlertDescription class="ml-2">{{ notificacao.mensagem }}</AlertDescription>
      </Alert>
    </div>

    <section class="flex-1 py-4 md:py-6 px-3 md:px-6">
      <div class="container mx-auto max-w-7xl">

        <Tabs v-model="currentTab" class="w-full space-y-6">

          <TabsList class="grid w-full grid-cols-3 h-auto max-w-md mx-auto p-1">
            <TabsTrigger value="explicacao" class="text-xs md:text-sm py-2">O que é?</TabsTrigger>
            <TabsTrigger value="criar" class="text-xs md:text-sm py-2">Criar Conteúdo</TabsTrigger>
            <TabsTrigger value="gerenciar" class="text-xs md:text-sm py-2">Gerenciar Conteúdo</TabsTrigger>
          </TabsList>

          <TabsContent value="explicacao" class="animate-in fade-in slide-in-from-bottom-2 duration-500">
            <div class="grid grid-cols-1 md:grid-cols-5 gap-6 md:gap-8 items-start max-w-6xl mx-auto">
              <div class="md:col-span-3 space-y-4 md:space-y-6 pt-2 md:pt-4">
                <h2 class="text-xl md:text-2xl font-bold text-wine-red dark:text-off-white text-center md:text-left">
                  Liberte sua Criatividade
                </h2>
                <div class="text-sm md:text-base text-muted-foreground leading-relaxed text-left md:text-justify space-y-4">
                  <p>
                    <strong>Homebrew</strong> é o coração pulsante da comunidade de RPG. O sistema oficial de Tormenta 20 é vasto, mas a sua imaginação é infinita.
                  </p>
                  <p>
                    Aqui você pode materializar aquela raça exótica da sua lore, criar divindades esquecidas ou inventar estilos de luta únicos.
                  </p>
                </div>

                <Alert class="bg-mustard/10 border-mustard text-dark-brown dark:text-off-white shadow-sm mt-4">
                  <font-awesome-icon icon="fa-solid fa-triangle-exclamation" class="text-mustard" />
                  <AlertTitle class="ml-2 font-bold text-sm">Atenção, Mestre!</AlertTitle>
                  <AlertDescription class="ml-2 text-xs leading-snug">
                    Conteúdos homebrew podem desbalancear o jogo. Sempre converse com seu mestre antes de usar em campanha.
                  </AlertDescription>
                </Alert>
              </div>

              <div class="md:col-span-2">
                <Card class="bg-muted/30 border-none shadow-sm h-full">
                  <CardHeader class="pb-2 text-center">
                    <CardTitle class="text-base md:text-lg text-wine-red dark:text-off-white">O que você pode criar?</CardTitle>
                  </CardHeader>
                  <CardContent class="pt-2">
                    <ul class="grid grid-cols-2 gap-y-3 gap-x-2 text-xs md:text-sm">
                      <li v-for="item in creationCards" :key="item.type" class="flex items-center gap-2 text-muted-foreground">
                        <div class="w-5 text-center">
                            <font-awesome-icon :icon="['fas', item.icon]" class="text-wine-red dark:text-off-white" />
                        </div>
                        {{ item.label }}
                      </li>
                    </ul>
                  </CardContent>
                </Card>
              </div>
            </div>
          </TabsContent>

          <TabsContent value="criar" class="animate-in fade-in slide-in-from-bottom-2 duration-500">
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
              <HomebrewCreationCard
                v-for="card in creationCards"
                :key="card.type"
                :type="card.type"
                :label="card.label"
                :icon="card.icon"
                :description="card.desc"
                @click="abrirModalCriacao"
              />
            </div>
          </TabsContent>

          <TabsContent value="gerenciar" class="space-y-6 animate-in fade-in slide-in-from-bottom-2 duration-500">

            <Card class="p-4 bg-muted/20">
              <div class="flex flex-col md:flex-row gap-4">
                <div class="w-full md:w-1/3">
                  <Label class="mb-2 block text-xs font-semibold">Tipo</Label>
                  <div class="relative">
                    <select
                      v-model="filtroTipo"
                      class="flex h-10 w-full items-center justify-between rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 appearance-none"
                    >
                      <option value="todos">Todos</option>
                      <option value="raca">Raças</option>
                      <option value="origem">Origens</option>
                      <option value="classe">Classes</option>
                      <option value="divindade">Divindades</option>
                      <option value="habilidade">Habilidades</option>
                      <option value="ataque">Ataques</option>
                    </select>
                    <font-awesome-icon icon="fa-solid fa-chevron-down" class="absolute right-3 top-3.5 text-muted-foreground pointer-events-none text-xs"/>
                  </div>
                </div>
                <div class="w-full md:w-2/3">
                  <Label class="mb-2 block text-xs font-semibold">Buscar</Label>
                  <Input v-model="filtroTexto" placeholder="Nome do homebrew..." class="h-10" />
                </div>
              </div>
            </Card>

            <div v-if="carregando" class="py-12 text-center">
              <font-awesome-icon icon="fa-solid fa-spinner" spin class="h-8 w-8 text-wine-red dark:text-off-white"/>
              <p class="text-muted-foreground mt-2 text-sm">Carregando grimório...</p>
            </div>

            <div v-else-if="homebrewsFiltrados.length === 0" class="flex flex-col items-center justify-center py-12 md:py-16 border border-dashed rounded-lg bg-muted/10">
              <div class="h-12 w-12 rounded-full bg-muted flex items-center justify-center mb-3">
                <font-awesome-icon icon="fa-solid fa-ghost" class="h-6 w-6 text-muted-foreground"/>
              </div>
              <h3 class="text-base font-bold">Nada por aqui</h3>
              <p class="text-muted-foreground text-sm text-center px-4">Nenhum homebrew encontrado com esses filtros.</p>
              <AppButton variant="tertiary" class="mt-4" @click="currentTab = 'criar'">Criar Agora</AppButton>
            </div>

            <div v-else class="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-4 gap-4">
              <HomebrewManageCard
                v-for="item in homebrewsFiltrados"
                :key="`${item.tipo}-${item.id}`"
                :item="item"
                @edit="editarHomebrew"
                @delete="excluirHomebrew"
              />
            </div>

          </TabsContent>
        </Tabs>
      </div>
    </section>

    <HomebrewFormModal
      :is-open="modalAberto"
      :type="tipoModalAtual as any"
      v-model="objetoEdicao"
      :loading="salvando"
      :racas="dadosAuxiliares.racas"
      :classes="dadosAuxiliares.classes"
      :origens="dadosAuxiliares.origens"
      :divindades="dadosAuxiliares.divindades"
      @update:is-open="modalAberto = $event"
      @close="modalAberto = false"
      @save="salvarItem"
    />

  </div>
</template>
