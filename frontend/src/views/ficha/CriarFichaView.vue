<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth.store'
import AppButton from '@/components/shared/AppButton.vue'
import { fichaService } from '@/services/api.service'

// Importando componentes do Shadcn Select
import {
  Select,
  SelectContent,
  SelectGroup,
  SelectItem,
  SelectLabel,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select'

// Hooks
const router = useRouter()
const authStore = useAuthStore()

// Estado
const criando = ref(false)
const carregandoDados = ref(true)
const incluirHomebrew = ref(false)
const dadosCriacao = ref<any>({
  racas: [],
  origens: [],
  classes: [],
  atributos: [],
  divindades: [],
})

const userId = computed(() => authStore.user?.id)

// Filtros (Computed)
const filtrarElemento = (lista: any[]) => {
  if (!lista) return []
  if (incluirHomebrew.value) {
    return lista.filter((item: any) => !item.homebrew || (item.homebrew && (!userId.value || item.dono === userId.value)))
  }
  return lista.filter((item: any) => !item.homebrew)
}

const racasFiltradas = computed(() => filtrarElemento(dadosCriacao.value.racas))
const origensFiltradas = computed(() => filtrarElemento(dadosCriacao.value.origens))
const classesFiltradas = computed(() => filtrarElemento(dadosCriacao.value.classes))
const divindadesFiltradas = computed(() => filtrarElemento(dadosCriacao.value.divindades))

// Formulário
const form = reactive({
  nome: '',
  divindade: '', // String para o Select funcionar bem
  raca: '',
  origem: '',
  classe: '',
  atributos: {} as Record<string, number>,
})

// Validação
const formularioValido = computed(() => {
  return (
    form.nome.trim() !== '' &&
    form.raca !== '' &&
    form.origem !== '' &&
    form.classe !== '' &&
    Object.keys(form.atributos).length > 0
  )
})

// Helpers de Texto
const nomesAtributos = {
  for: 'Força',
  des: 'Destreza',
  con: 'Constituição',
  int: 'Inteligência',
  sab: 'Sabedoria',
  car: 'Carisma',
}

function obterNomeAtributo(nome: string): string {
  return nomesAtributos[nome as keyof typeof nomesAtributos] || nome.toUpperCase()
}

// Lifecycle
onMounted(async () => {
  await carregarDadosCriacao()
})

async function carregarDadosCriacao() {
  carregandoDados.value = true
  try {
    const dados = await fichaService.obterDadosCriacao()
    dadosCriacao.value = dados

    // Inicializar atributos zerados
    form.atributos = {}
    if (dados.atributos) {
      dados.atributos.forEach((atributo: any) => {
        form.atributos[atributo.nome] = 0
      })
    }
  } catch (error) {
    console.error('Erro ao carregar dados:', error)
  } finally {
    carregandoDados.value = false
  }
}

// Ações
function cancelar() {
  router.back()
}

async function criarFicha() {
  if (!formularioValido.value) return

  criando.value = true
  try {
    // TRATAMENTO DO NONE
    // Se for "none" ou string vazia, enviamos undefined (null no JSON)
    const divindadeId = (form.divindade && form.divindade !== 'none')
      ? Number(form.divindade)
      : undefined

    const dadosFicha = {
      nome: form.nome,
      divindade: divindadeId, // Usando a variável tratada
      raca: Number(form.raca),
      origem: Number(form.origem),
      classe: Number(form.classe),
      atributos: form.atributos,
    }

    const novaFicha = await fichaService.criarFicha(dadosFicha)
    router.push('/ficha/' + novaFicha.id)

  } catch (error: any) {
    console.error('Erro ao criar ficha:', error)
    const mensagem = error.response?.data?.detail || 'Erro ao criar ficha.'
    alert(mensagem)
  } finally {
    criando.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-background py-8 px-4 sm:px-6 lg:px-8">

    <div class="mx-auto max-w-4xl space-y-8">

      <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 class="text-3xl font-bold font-title text-wine-red dark:text-off-white">
            Criar Novo Personagem
          </h1>
          <p class="text-muted-foreground mt-1">
            Preencha os detalhes iniciais para começar sua aventura em Arton.
          </p>
        </div>

        <div class="hidden sm:block">
          <AppButton variant="tertiary" @click="cancelar">
            <template #icon-left>
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 19-7-7 7-7"/><path d="M19 12H5"/></svg>
            </template>
            Voltar
          </AppButton>
        </div>
      </div>

      <div class="rounded-xl border border-border bg-card shadow-sm overflow-hidden">

        <div v-if="carregandoDados" class="p-12 flex flex-col items-center justify-center text-muted-foreground">
          <font-awesome-icon icon="fa-solid fa-spinner" spin class="text-3xl mb-4 text-wine-red" />
          <p>Carregando regras do sistema...</p>
        </div>

        <form v-else @submit.prevent="criarFicha" class="flex flex-col">

          <div class="p-6 sm:p-8 space-y-8">

            <div class="space-y-4">
              <h2 class="text-lg font-semibold text-foreground border-b border-border pb-2">
                Informações Básicas
              </h2>

              <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="space-y-2">
                  <label class="text-sm font-medium leading-none">
                    Nome do Personagem <span class="text-bright-red">*</span>
                  </label>
                  <input
                    v-model="form.nome"
                    type="text"
                    required
                    placeholder="Ex: Valdres, o Bravo"
                    class="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2"
                  />
                </div>

                <div class="space-y-2 flex flex-col justify-end">
                   <div class="flex items-center space-x-3 p-2 rounded-md border border-input bg-muted/20 h-10 hover:bg-muted/30 transition-colors">
                    <input
                      id="hb-check"
                      v-model="incluirHomebrew"
                      type="checkbox"
                      class="h-4 w-4 rounded border-gray-300 text-wine-red focus:ring-wine-red cursor-pointer"
                    >
                    <label
                      for="hb-check"
                      class="text-sm font-medium leading-none cursor-pointer select-none flex-1"
                    >
                      Permitir conteúdo Homebrew
                    </label>
                  </div>
                </div>
              </div>
            </div>

            <div class="space-y-4">
              <h2 class="text-lg font-semibold text-foreground border-b border-border pb-2">
                A Essência
              </h2>

              <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="space-y-2">
                  <label class="text-sm font-medium">Raça <span class="text-bright-red">*</span></label>
                  <Select v-model="form.raca">
                    <SelectTrigger>
                      <SelectValue placeholder="Selecione a raça" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectGroup>
                        <SelectLabel>Raças Disponíveis</SelectLabel>
                        <SelectItem
                          v-for="raca in racasFiltradas"
                          :key="raca.id"
                          :value="String(raca.id)"
                        >
                          {{ raca.nome }}
                          <span v-if="raca.homebrew" class="ml-1 text-xs text-muted-foreground">(HB)</span>
                        </SelectItem>
                      </SelectGroup>
                    </SelectContent>
                  </Select>
                </div>

                <div class="space-y-2">
                  <label class="text-sm font-medium">Classe <span class="text-bright-red">*</span></label>
                  <Select v-model="form.classe">
                    <SelectTrigger>
                      <SelectValue placeholder="Selecione a classe" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectGroup>
                        <SelectLabel>Classes Disponíveis</SelectLabel>
                        <SelectItem
                          v-for="classe in classesFiltradas"
                          :key="classe.id"
                          :value="String(classe.id)"
                        >
                          {{ classe.nome }}
                          <span v-if="classe.homebrew" class="ml-1 text-xs text-muted-foreground">(HB)</span>
                        </SelectItem>
                      </SelectGroup>
                    </SelectContent>
                  </Select>
                </div>

                <div class="space-y-2">
                  <label class="text-sm font-medium">Origem <span class="text-bright-red">*</span></label>
                  <Select v-model="form.origem">
                    <SelectTrigger>
                      <SelectValue placeholder="Selecione a origem" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectGroup>
                         <SelectItem
                          v-for="origem in origensFiltradas"
                          :key="origem.id"
                          :value="String(origem.id)"
                        >
                          {{ origem.nome }}
                          <span v-if="origem.homebrew" class="ml-1 text-xs text-muted-foreground">(HB)</span>
                        </SelectItem>
                      </SelectGroup>
                    </SelectContent>
                  </Select>
                </div>

                <div class="space-y-2">
                  <div class="flex justify-between">
                    <label class="text-sm font-medium">Divindade</label>
                    <span class="text-xs text-muted-foreground">
                      {{ divindadesFiltradas.length }} carregadas
                    </span>
                  </div>

                  <Select v-model="form.divindade">
                    <SelectTrigger>
                      <SelectValue placeholder="Selecione (Opcional)" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectGroup>
                        <SelectLabel>Opções</SelectLabel>

                        <SelectItem value="none">
                          <span class="text-muted-foreground italic">Nenhuma</span>
                        </SelectItem>

                        <SelectItem
                          v-for="divindade in divindadesFiltradas"
                          :key="divindade.id"
                          :value="String(divindade.id)"
                        >
                          {{ divindade.nome }}
                          <span v-if="divindade.homebrew" class="ml-1 text-xs text-muted-foreground">(HB)</span>
                        </SelectItem>
                      </SelectGroup>
                    </SelectContent>
                  </Select>
                </div>
              </div>
            </div>

            <div class="space-y-6">
              <div class="flex items-center justify-between border-b border-border pb-2">
                <h2 class="text-lg font-semibold text-foreground">
                  Atributos Iniciais
                </h2>
                <span class="text-xs text-muted-foreground bg-muted px-2 py-1 rounded">
                  Valores Base
                </span>
              </div>

              <div class="grid grid-cols-2 xs:grid-cols-3 md:grid-cols-6 gap-4">
                <div
                  v-for="atributo in dadosCriacao.atributos"
                  :key="atributo.id"
                  class="relative group"
                >
                  <div class="flex flex-col h-full rounded-lg border border-border bg-card hover:border-wine-red/50 transition-colors overflow-hidden">
                    <div class="bg-muted/30 p-2 text-center border-b border-border">
                      <label class="text-xs font-bold uppercase tracking-wider text-muted-foreground block group-hover:text-wine-red transition-colors">
                        {{ atributo.nome.substring(0, 3) }}
                      </label>
                      <span class="text-[10px] text-muted-foreground/70 hidden sm:block">
                        {{ obterNomeAtributo(atributo.nome) }}
                      </span>
                    </div>
                    <div class="p-2 flex-1 flex items-center justify-center bg-background">
                      <input
                        v-model.number="form.atributos[atributo.nome]"
                        type="number"
                        min="-10"
                        max="30"
                        class="w-full text-center text-xl font-bold bg-transparent border-none focus:ring-0 p-0 text-foreground"
                      />
                    </div>
                  </div>
                </div>
              </div>

              <p class="text-sm text-muted-foreground text-center bg-muted/20 p-3 rounded-md border border-dashed border-border">
                <strong>Dica:</strong> Em Tormenta 20, os atributos iniciais geralmente variam entre -1 e 4 (compra de pontos) ou são definidos por rolagem de dados.
              </p>
            </div>
          </div>

          <div class="bg-muted/20 p-6 sm:px-8 border-t border-border flex flex-col-reverse sm:flex-row items-center justify-end gap-3">
            <AppButton
              variant="ghost"
              class="w-full sm:w-auto"
              @click="cancelar"
              :disabled="criando"
            >
              Cancelar
            </AppButton>

            <AppButton
              variant="primary"
              size="lg"
              class="w-full sm:w-auto min-w-[150px]"
              @click="criarFicha"
              :loading="criando"
              :disabled="!formularioValido"
            >
              <template #icon-left>
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M12 5v14"/></svg>
              </template>
              Criar Ficha
            </AppButton>
          </div>

        </form>
      </div>
    </div>
  </div>
</template>
