<script setup lang="ts">
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'

defineProps<{
  deslocamento: string
  tamanho: string
  proficiencias: string
}>()
</script>

<template>
  <div class="space-y-4">
    <div class="grid grid-cols-2 gap-4">
      <div class="space-y-1">
        <label class="text-sm font-medium leading-none text-muted-foreground">
          Deslocamento
        </label>
        <Input
          class="h-9 bg-muted/50"
          type="text"
          :model-value="deslocamento"
          readonly
        />
      </div>
      <div class="space-y-1">
        <label class="text-sm font-medium leading-none text-muted-foreground">
          Tamanho
        </label>
        <Input
            class="h-9 bg-muted/50"
          type="text"
            :model-value="tamanho"
          readonly
        />
      </div>
    </div>

    <div class="space-y-2">
      <label class="text-sm font-medium leading-none text-muted-foreground">Proficiências</label>
      <Textarea
        class="min-h-[80px] bg-muted/50 resize-none"
        placeholder="Proficiências do personagem..."
        readonly
        :model-value="proficiencias"
      />
    </div>
  </div>
</template>
