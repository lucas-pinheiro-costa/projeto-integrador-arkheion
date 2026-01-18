<script setup lang="ts">
import { Card, CardContent } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Sparkles } from 'lucide-vue-next'

interface Habilidade {
  id: number
  nome: string
  descricao?: string
  custo_pm?: number
  origem?: string
  ativo?: boolean
}

defineProps<{
  habilidade: Habilidade
}>()

const origemMap: Record<string, string> = {
  'rc': 'Raça', 'cl': 'Classe', 'or': 'Origem', 'default': '',
  'div': 'Divindade', 'ge': 'Geral'
}

function getBadgeVariant(hab: Habilidade) {
  if (hab.custo_pm) return 'outline' // PM costuma ser outline ou cor específica
  return 'secondary' // Passiva/Ativa usa secondary (cinza)
}

function getBadgeLabel(hab: Habilidade) {
  if (hab.custo_pm) return `${hab.custo_pm} PM`
  // Se tiver a prop 'ativo' vindo do backend, usa ela, senão infere 'Passiva'
  return hab.ativo ? 'Ativa' : 'Passiva'
}
</script>

<template>
  <Card class="cursor-pointer transition-all hover:border-primary hover:bg-muted/10 group h-full bg-card shadow-sm border-border">
    <CardContent class="p-3 flex flex-col h-full gap-2">

      <div class="flex items-center justify-between gap-2">

        <div class="flex items-center gap-2 min-w-0 overflow-hidden">
          <div class="shrink-0 p-1.5 rounded-md bg-secondary text-secondary-foreground group-hover:bg-primary group-hover:text-primary-foreground transition-colors flex items-center justify-center">
            <Sparkles class="w-3.5 h-3.5" />
          </div>
          <span class="font-bold text-sm leading-none truncate pt-0.5">
            {{ habilidade.nome }}
          </span>
        </div>

        <Badge
          :variant="getBadgeVariant(habilidade)"
          class="shrink-0 text-[10px] font-medium px-1.5 h-5"
          :class="habilidade.custo_pm ? 'border-blue-200 text-blue-600 bg-blue-50 dark:bg-blue-950 dark:text-blue-300 dark:border-blue-800' : 'bg-muted text-muted-foreground'"
        >
          {{ getBadgeLabel(habilidade) }}
        </Badge>
      </div>

      <div class="flex-1 min-h-[2.5rem]">
        <p class="text-xs text-muted-foreground line-clamp-2 leading-relaxed">
          {{ habilidade.descricao || 'Sem descrição.' }}
        </p>
      </div>

      <div class="mt-auto pt-2 border-t border-dashed border-border/50 flex justify-between items-center">
        <span class="text-[9px] uppercase font-bold tracking-wider text-muted-foreground/60">
           {{ origemMap[habilidade.origem] || habilidade.origem || 'GERAL' }}
        </span>
      </div>

    </CardContent>
  </Card>
</template>
