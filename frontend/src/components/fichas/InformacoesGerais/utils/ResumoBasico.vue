<script setup lang="ts">
import { Badge } from '@/components/ui/badge'

interface NivelClasse {
  id: number
  classe?: { nome: string }
  nivel: number
}

defineProps<{
  raca?: string
  origem?: string
  divindade?: string
  classes: NivelClasse[]
}>()
</script>

<template>
  <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 text-sm">
    <div class="flex flex-col space-y-1">
      <span class="font-semibold text-muted-foreground">Raça</span>
      <span v-if="raca">{{ raca }}</span>
      <span v-else class="italic text-muted-foreground">Não definida</span>
    </div>

    <div class="flex flex-col space-y-1">
      <span class="font-semibold text-muted-foreground">Origem</span>
      <span v-if="origem">{{ origem }}</span>
      <span v-else class="italic text-muted-foreground">Não definida</span>
    </div>

    <div class="flex flex-col space-y-1 sm:col-span-2">
      <span class="font-semibold text-muted-foreground">Classe(s)</span>
      <div v-if="classes.length > 0" class="flex flex-wrap gap-2">
        <Badge variant="secondary" v-for="nc in classes" :key="nc.id">
          {{ nc.classe?.nome }} (Nv. {{ nc.nivel }})
        </Badge>
      </div>
      <span v-else class="italic text-muted-foreground">Nenhuma</span>
    </div>

    <div class="flex flex-col space-y-1 sm:col-span-2">
      <span class="font-semibold text-muted-foreground">Divindade</span>
      <span>{{ divindade || 'Nenhuma' }}</span>
    </div>
  </div>
</template>
