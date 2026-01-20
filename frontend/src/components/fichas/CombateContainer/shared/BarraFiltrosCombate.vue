<script setup lang="ts">
import { Search, Settings2, Filter } from 'lucide-vue-next'
import { Input } from '@/components/ui/input'
import AppButton from '@/components/shared/AppButton.vue'
import { Label } from '@/components/ui/label'
import { Switch } from '@/components/ui/switch'
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select'
import { ref } from 'vue'

export interface FiltrosCombateState {
  termo: string
  raca: string
  origem: string
  classe: string
  homebrew: boolean
}

// Adicionada a prop opcional 'exibirBotaoFiltros' com default true
const props = withDefaults(defineProps<{
  filtros: FiltrosCombateState
  opcoes: {
    racas: any[]
    origens: any[]
    classes: any[]
  }
  textoBotao: string
  placeholder: string
  exibirBotaoFiltros?: boolean
}>(), {
  exibirBotaoFiltros: true
})

defineEmits(['click-gerenciar', 'update:filtros'])

const mostrarFiltrosAvancados = ref(false)
</script>

<template>
  <div class="space-y-3">

    <div class="flex flex-col gap-2">
      <div class="flex w-full gap-2 items-stretch">
        <div class="relative flex-1">
          <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground pointer-events-none" />
          <Input
            :model-value="filtros.termo"
            @update:model-value="(v) => $emit('update:filtros', { ...filtros, termo: String(v) })"
            type="text"
            :placeholder="placeholder"
            class="pl-9 w-full bg-background"
          />
        </div>

        <AppButton
          v-if="exibirBotaoFiltros"
          variant="tertiary"
          size="icon"
          class="shrink-0"
          :class="mostrarFiltrosAvancados ? 'bg-muted text-foreground' : ''"
          @click="mostrarFiltrosAvancados = !mostrarFiltrosAvancados"
          title="Filtros Avançados"
        >
          <Filter class="w-4 h-4" />
        </AppButton>

        <AppButton
          variant="secondary"
          @click="$emit('click-gerenciar')"
          class="shrink-0 gap-2 font-semibold"
        >
          <Settings2 class="w-4 h-4" />
          <span class="hidden sm:inline">Gerenciar</span>
        </AppButton>
      </div>
    </div>

    <div v-if="exibirBotaoFiltros && mostrarFiltrosAvancados" class="grid grid-cols-2 md:grid-cols-4 gap-3 p-3 bg-muted/30 rounded-lg border border-border animate-in slide-in-from-top-2 fade-in duration-200">

      <div class="space-y-1">
        <Label class="text-[10px] uppercase text-muted-foreground font-bold tracking-wider">Raça</Label>
        <Select :model-value="filtros.raca" @update:model-value="(v) => $emit('update:filtros', { ...filtros, raca: v })">
          <SelectTrigger class="h-8 text-xs bg-background"><SelectValue placeholder="Todas" /></SelectTrigger>
          <SelectContent>
            <SelectItem value="todas">Todas</SelectItem>
            <SelectItem v-for="r in opcoes.racas" :key="r.id" :value="String(r.id)">{{ r.nome }}</SelectItem>
          </SelectContent>
        </Select>
      </div>

      <div class="space-y-1">
        <Label class="text-[10px] uppercase text-muted-foreground font-bold tracking-wider">Origem</Label>
        <Select :model-value="filtros.origem" @update:model-value="(v) => $emit('update:filtros', { ...filtros, origem: v })">
          <SelectTrigger class="h-8 text-xs bg-background"><SelectValue placeholder="Todas" /></SelectTrigger>
          <SelectContent>
            <SelectItem value="todas">Todas</SelectItem>
            <SelectItem v-for="o in opcoes.origens" :key="o.id" :value="String(o.id)">{{ o.nome }}</SelectItem>
          </SelectContent>
        </Select>
      </div>

      <div class="space-y-1">
        <Label class="text-[10px] uppercase text-muted-foreground font-bold tracking-wider">Classe</Label>
        <Select :model-value="filtros.classe" @update:model-value="(v) => $emit('update:filtros', { ...filtros, classe: v })">
          <SelectTrigger class="h-8 text-xs bg-background"><SelectValue placeholder="Todas" /></SelectTrigger>
          <SelectContent>
            <SelectItem value="todas">Todas</SelectItem>
            <SelectItem v-for="c in opcoes.classes" :key="c.id" :value="String(c.id)">{{ c.nome }}</SelectItem>
          </SelectContent>
        </Select>
      </div>

      <div class="flex flex-col justify-end">
        <div class="flex items-center justify-between border rounded px-3 h-8 bg-background cursor-pointer hover:bg-muted/50 transition-colors" @click="$emit('update:filtros', { ...filtros, homebrew: !filtros.homebrew })">
          <Label class="text-xs cursor-pointer pointer-events-none">Homebrew</Label>
          <Switch :checked="filtros.homebrew" class="scale-75 origin-right pointer-events-none" />
        </div>
      </div>
    </div>

  </div>
</template>
