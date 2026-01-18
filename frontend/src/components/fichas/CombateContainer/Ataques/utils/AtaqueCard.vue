<script setup lang="ts">
import { Card, CardContent } from '@/components/ui/card'
import { Sword } from 'lucide-vue-next'

interface Ataque {
  id: number
  nome: string
  dano: string
  tipo_dano?: string
  critico?: string
  alcance?: string
  teste?: string
}

defineProps<{
  ataque: Ataque
}>()
</script>

<template>
  <Card class="cursor-pointer transition-all hover:border-primary/50 hover:shadow-md active:scale-95 bg-card group h-full">
    <CardContent class="p-4 flex flex-col justify-between h-full gap-3">

      <div class="flex items-center gap-2">
        <div class="p-2 bg-primary/10 rounded-full text-primary group-hover:bg-primary group-hover:text-primary-foreground transition-colors">
          <Sword class="w-4 h-4" />
        </div>
        <span class="font-bold text-sm line-clamp-1" :title="ataque.nome">
          {{ ataque.nome }}
        </span>
      </div>

      <div class="text-center py-2 bg-muted/30 rounded-md border border-border/50">
        <span class="block text-xl font-black text-primary tracking-tight">
          {{ ataque.dano }}
        </span>
        <span class="text-[10px] uppercase text-muted-foreground font-semibold" v-if="ataque.tipo_dano">
          {{ ataque.tipo_dano }}
        </span>
      </div>

      <div class="flex justify-between text-xs text-muted-foreground mt-auto pt-2 border-t border-dashed">
        <div class="flex flex-col">
          <span class="text-[10px]">Crítico</span>
          <span class="font-medium text-foreground">{{ ataque.critico || '20/x2' }}</span>
        </div>
        <div class="flex flex-col items-end">
          <span class="text-[10px]">Alcance</span>
          <span class="font-medium text-foreground">{{ ataque.alcance || 'Curto' }}</span>
        </div>
      </div>

    </CardContent>
  </Card>
</template>
