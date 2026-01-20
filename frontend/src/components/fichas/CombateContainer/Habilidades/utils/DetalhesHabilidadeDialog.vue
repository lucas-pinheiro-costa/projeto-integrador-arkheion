<script setup lang="ts">
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogFooter
} from '@/components/ui/dialog'
import AppButton from '@/components/shared/AppButton.vue'
import { Badge } from '@/components/ui/badge'

interface Habilidade {
  id: number
  nome: string
  descricao?: string
  custo_pm?: number
  origem?: string
}

defineProps<{
  isOpen: boolean
  habilidade: Habilidade | null
}>()

defineEmits(['close'])

const origemLabels: Record<string, string> = {
  'rc': 'Raça',
  'cl': 'Classe',
  'or': 'Origem',
  'div': 'Divindade',
  'ge': 'Geral',
  'to': 'Tormenta'
}
</script>

<template>
  <Dialog :open="isOpen" @update:open="(val) => !val && $emit('close')">
    <DialogContent class="sm:max-w-[600px] p-6 bg-card border-border flex flex-col gap-4">

      <DialogHeader class="space-y-2">
        <div class="flex flex-col gap-1">
          <DialogTitle class="text-2xl font-bold font-title text-primary dark:text-foreground uppercase tracking-wide">
            {{ habilidade?.nome }}
          </DialogTitle>

          <div class="flex items-center gap-3">
            <span v-if="habilidade?.origem" class="text-xs font-bold text-muted-foreground uppercase tracking-widest">
              {{ origemLabels[habilidade.origem] || habilidade.origem }}
            </span>

            <Badge
              v-if="habilidade?.custo_pm"
              variant="outline"
              class="h-5 px-2 text-[10px] font-bold border-blue-200 text-blue-600 bg-blue-50 dark:bg-blue-950/50 dark:text-blue-300 dark:border-blue-800"
            >
              {{ habilidade.custo_pm }} PM
            </Badge>
          </div>
        </div>
      </DialogHeader>

      <div class="w-full min-h-[120px] max-h-[450px] rounded-lg border bg-muted/20 p-5 overflow-y-auto custom-scrollbar shadow-inner">
        <p class="text-sm leading-7 whitespace-pre-line text-foreground/90 text-justify">
          {{ habilidade?.descricao || 'Nenhuma descrição disponível.' }}
        </p>
      </div>

      <DialogFooter>
        <AppButton @click="$emit('close')" class="w-full sm:w-auto">Fechar</AppButton>
      </DialogFooter>

    </DialogContent>
  </Dialog>
</template>
