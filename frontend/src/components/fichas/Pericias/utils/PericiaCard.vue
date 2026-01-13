<script setup lang="ts">
import { Card, CardContent } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'

interface Pericia {
  id: number
  pericia: { nome: string; [key: string]: any }
  valor_calculado?: number
  treinado: boolean
}

const props = defineProps<{
  pericia: Pericia
}>()

const NOMES_PERICIAS: Record<string, string> = {
  'acr': 'Acrobacia', 'ade': 'Adestramento', 'atl': 'Atletismo', 'atu': 'Atuação',
  'cav': 'Cavalgar', 'con': 'Conhecimento', 'cur': 'Cura', 'dip': 'Diplomacia',
  'eng': 'Enganação', 'for': 'Fortitude', 'fur': 'Furtividade', 'gue': 'Guerra',
  'ini': 'Iniciativa', 'int': 'Intimidação', 'inu': 'Intuição', 'inv': 'Investigação',
  'jog': 'Jogatina', 'lad': 'Ladinagem', 'lut': 'Luta', 'mis': 'Misticismo',
  'nob': 'Nobreza', 'ofi': 'Ofício', 'per': 'Percepção', 'pil': 'Pilotagem',
  'pon': 'Pontaria', 'ref': 'Reflexos', 'rel': 'Religião', 'sob': 'Sobrevivência',
  'von': 'Vontade'
}

function getNomeDisplay() {
  const nomeOriginal = props.pericia.pericia?.nome
  if (!nomeOriginal) return 'Desconhecido'
  return NOMES_PERICIAS[nomeOriginal] || nomeOriginal
}
</script>

<template>
  <Card
    class="cursor-pointer transition-all hover:border-primary/50 hover:shadow-md active:scale-95 bg-card"
  >
    <CardContent class="p-3 flex flex-col items-center justify-center text-center h-full gap-2 relative">
      <div v-if="pericia.treinado" class="absolute top-2 right-2">
        <span class="flex h-2 w-2 rounded-full bg-primary" title="Treinado"></span>
      </div>

      <span class="text-xs font-semibold text-muted-foreground uppercase tracking-wide line-clamp-1">
        {{ getNomeDisplay() }}
      </span>

      <span class="text-2xl font-bold text-foreground">
        {{ pericia.valor_calculado }}
      </span>
    </CardContent>
  </Card>
</template>
