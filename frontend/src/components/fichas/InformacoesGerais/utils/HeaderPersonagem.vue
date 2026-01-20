<script setup lang="ts">
import { Button } from '@/components/ui/button'

defineProps<{
  nome: string
  nivel: number
}>()

defineEmits(['abrir-levelup'])
</script>

<template>
  <div class="flex flex-col sm:flex-row items-center justify-between gap-4">
    <div class="text-center sm:text-left">
      <h2 class="text-2xl font-bold tracking-tight text-foreground">
        {{ nome }}
      </h2>
      <p class="text-sm text-muted-foreground">
        Nível {{ nivel }}
      </p>
    </div>
    <Button @click="$emit('abrir-levelup')" variant="default">
      Subir de Nível
    </Button>
  </div>
</template>
