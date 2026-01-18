<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import type { FiltrosBuscaAvancada } from '@/models/filtros.model'
import { Classe, Raca, Origem, Divindade } from '@/models'
import { fichaService } from '@/services/api.service'

// Shadcn UI
import AppButton from '@/components/shared/AppButton.vue'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'

const emit = defineEmits<{
  (e: 'busca', filtros: FiltrosBuscaAvancada): void
}>()

// Dados para os selects
const classes = ref<Classe[]>([])
const racas = ref<Raca[]>([])
const origens = ref<Origem[]>([])
const divindades = ref<Divindade[]>([])

// Estados de carregamento
const classeCarregadas = ref(false)
const racasCarregadas = ref(false)
const origensCarregadas = ref(false)
const divindadesCarregadas = ref(false)

// Filtros
const filtros = reactive<FiltrosBuscaAvancada>({
  nome: '',
  nivel_min: undefined,
  nivel_max: undefined,
  classe: [],
  raca: [],
  origem: [],
  divindade: undefined
})

// Carregar dados de referência
onMounted(async () => {
  try {
    const dadosCriacao = await fichaService.obterDadosCriacao()

    classes.value = dadosCriacao.classes || []
    classeCarregadas.value = true

    racas.value = dadosCriacao.racas || []
    racasCarregadas.value = true

    origens.value = dadosCriacao.origens || []
    origensCarregadas.value = true

    divindades.value = dadosCriacao.divindades || []
    divindadesCarregadas.value = true
  } catch (error) {
    console.error('Erro ao carregar dados para a busca avançada:', error)
  }
})

function aplicarFiltros() {
  emit('busca', { ...filtros })
}

function limparFiltros() {
  Object.assign(filtros, {
    nome: '',
    nivel_min: undefined,
    nivel_max: undefined,
    classe: [],
    raca: [],
    origem: [],
    divindade: undefined
  })

  aplicarFiltros()
}
</script>

<template>
  <div class="space-y-6">
    <div class="grid gap-6 md:grid-cols-2 lg:grid-cols-4">

      <div class="space-y-2 md:col-span-2 lg:col-span-4">
        <Label class="text-foreground/90">Nome do Personagem</Label>
        <Input
          v-model="filtros.nome"
          type="text"
          placeholder="Ex: Arton, o Bárbaro"
        />
      </div>

      <div class="space-y-2 lg:col-span-2">
        <Label class="text-foreground/90">Faixa de Nível</Label>
        <div class="flex items-center gap-2">
          <Input
            v-model.number="filtros.nivel_min"
            type="number"
            min="1"
            max="20"
            placeholder="Min"
          />
          <span class="text-muted-foreground">-</span>
          <Input
            v-model.number="filtros.nivel_max"
            type="number"
            min="1"
            max="20"
            placeholder="Max"
          />
        </div>
      </div>

      <div v-if="divindadesCarregadas" class="space-y-2 lg:col-span-2">
        <Label class="text-foreground/90">Divindade</Label>
        <div class="relative">
          <select
            v-model="filtros.divindade"
            class="flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 appearance-none"
          >
            <option :value="undefined">Qualquer divindade</option>
            <option v-for="divindade in divindades" :key="divindade.id" :value="divindade.id">
              {{ divindade.nome }}
            </option>
          </select>
          <font-awesome-icon icon="fa-solid fa-chevron-down" class="absolute right-3 top-1/2 -translate-y-1/2 h-3 w-3 text-muted-foreground pointer-events-none" />
        </div>
      </div>

      <div v-if="classeCarregadas" class="space-y-2 md:col-span-1">
        <div class="flex items-center justify-between">
          <Label class="text-foreground/90">Classes</Label>
          <span class="text-[10px] text-muted-foreground uppercase tracking-wider">Ctrl + Click</span>
        </div>
        <select
          multiple
          v-model="filtros.classe"
          class="custom-scrollbar flex w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 min-h-[100px]"
        >
          <option v-for="classe in classes" :key="classe.id" :value="classe.id">
            {{ classe.nome }}
          </option>
        </select>
      </div>

      <div v-if="racasCarregadas" class="space-y-2 md:col-span-1">
        <div class="flex items-center justify-between">
          <Label class="text-foreground/90">Raças</Label>
          <span class="text-[10px] text-muted-foreground uppercase tracking-wider">Ctrl + Click</span>
        </div>
        <select
          multiple
          v-model="filtros.raca"
          class="custom-scrollbar flex w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 min-h-[100px]"
        >
          <option v-for="raca in racas" :key="raca.id" :value="raca.id">
            {{ raca.nome }}
          </option>
        </select>
      </div>

      <div v-if="origensCarregadas" class="space-y-2 md:col-span-2 lg:col-span-2">
        <div class="flex items-center justify-between">
          <Label class="text-foreground/90">Origens</Label>
          <span class="text-[10px] text-muted-foreground uppercase tracking-wider">Ctrl + Click</span>
        </div>
        <select
          multiple
          v-model="filtros.origem"
          class="custom-scrollbar flex w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 min-h-[100px]"
        >
          <option v-for="origem in origens" :key="origem.id" :value="origem.id">
            {{ origem.nome }}
          </option>
        </select>
      </div>

    </div>

    <div class="flex flex-col-reverse gap-3 sm:flex-row sm:justify-end pt-2">
      <AppButton variant="tertiary" @click="limparFiltros">
        <template #icon-left>
          <font-awesome-icon icon="fa-solid fa-eraser" class="mr-2" />
        </template>
        Limpar Filtros
      </AppButton>

      <AppButton variant="secondary" @click="aplicarFiltros">
        <template #icon-left>
          <font-awesome-icon icon="fa-solid fa-search" class="mr-2" />
        </template>
        Aplicar Filtros
      </AppButton>
    </div>
  </div>
</template>
