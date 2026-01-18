<script setup lang="ts">
import { Card, CardContent } from '@/components/ui/card'
import { Input } from '@/components/ui/input'

defineProps<{
  ca: number
  cd: number
}>()

defineEmits(['update-ca', 'update-cd'])
</script>

<template>
  <div class="grid grid-cols-2 gap-4">
    <Card class="bg-muted/30">
      <CardContent class="p-4 flex flex-col items-center justify-center text-center">
        <strong class="text-sm text-muted-foreground uppercase tracking-wide mb-1" title="Classe de Armadura">Defesa (CA)</strong>
        <Input
          class="h-12 w-20 text-center text-2xl font-bold border-muted-foreground/20 bg-background shadow-sm"
          type="number"
          :model-value="ca"
          @update:model-value="$emit('update-ca', $event)"
        />
      </CardContent>
    </Card>

    <Card class="bg-muted/30">
      <CardContent class="p-4 flex flex-col items-center justify-center text-center">
        <strong class="text-sm text-muted-foreground uppercase tracking-wide mb-1" title="Classe de Dificuldade">Testes (CD)</strong>
        <Input
          class="h-12 w-20 text-center text-2xl font-bold border-muted-foreground/20 bg-background shadow-sm"
          type="number"
          :model-value="cd"
          @update:model-value="$emit('update-cd', $event)"
        />
      </CardContent>
    </Card>
  </div>
</template>
