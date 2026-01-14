<script setup lang="ts">
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter
} from '@/components/ui/dialog'
import AppButton from '@/components/shared/AppButton.vue'
import { Badge } from '@/components/ui/badge'

interface Ataque {
  id: number
  nome: string
  dano: string
  tipo_dano?: string
  critico?: string
  alcance?: string
  teste?: string
  descricao?: string
}

defineProps<{
  isOpen: boolean
  ataque: Ataque | null
}>()

defineEmits(['close'])
</script>

<template>
  <Dialog :open="isOpen" @update:open="(val) => !val && $emit('close')">
    <DialogContent class="sm:max-w-[400px]">
      <DialogHeader>
        <div class="flex items-center justify-between pr-4">
          <DialogTitle class="text-xl flex items-center gap-2">
            {{ ataque?.nome }}
          </DialogTitle>
          <Badge variant="outline" v-if="ataque?.tipo_dano">{{ ataque.tipo_dano }}</Badge>
        </div>
        <DialogDescription>Detalhes do ataque</DialogDescription>
      </DialogHeader>

      <div class="grid gap-4 py-4" v-if="ataque">
        <div class="grid grid-cols-2 gap-4">
          <div class="space-y-1">
            <span class="text-xs font-medium text-muted-foreground">Dano</span>
            <div class="text-2xl font-bold">{{ ataque.dano }}</div>
          </div>
          <div class="space-y-1 text-right">
            <span class="text-xs font-medium text-muted-foreground">Crítico</span>
            <div class="text-lg font-semibold">{{ ataque.critico || '-' }}</div>
          </div>
        </div>

        <div class="grid grid-cols-2 gap-4 border-t pt-4">
          <div class="space-y-1">
            <span class="text-xs font-medium text-muted-foreground">Alcance</span>
            <p class="text-sm">{{ ataque.alcance || '-' }}</p>
          </div>
          <div class="space-y-1 text-right">
            <span class="text-xs font-medium text-muted-foreground">Teste</span>
            <p class="text-sm">{{ ataque.teste || '-' }}</p>
          </div>
        </div>

        <div class="bg-muted p-3 rounded-md text-sm text-muted-foreground italic whitespace-pre-line" v-if="ataque.descricao">
          {{ ataque.descricao }}
        </div>
      </div>

      <DialogFooter>
        <AppButton variant="secondary" @click="$emit('close')">Fechar</AppButton>
      </DialogFooter>
    </DialogContent>
  </Dialog>
</template>
