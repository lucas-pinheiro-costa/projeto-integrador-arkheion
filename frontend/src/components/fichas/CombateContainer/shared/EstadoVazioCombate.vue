<script setup lang="ts">
import AppButton from '@/components/shared/AppButton.vue'
import { PlusCircle } from 'lucide-vue-next'

defineProps<{
  mensagem: string
  textoBotao: string
}>()

defineEmits(['click-acao'])
</script>

<template>
  <div class="flex flex-col items-center justify-center py-10 border-2 border-dashed rounded-lg text-muted-foreground gap-2 mt-4 bg-muted/5">
    <p>{{ mensagem }}</p>

    <AppButton
      variant="ghost"
      size="sm"
      @click="$emit('click-acao')"
      class="text-primary hover:text-primary/80"
    >
      <PlusCircle class="w-4 h-4 mr-2" />
      {{ textoBotao }}
    </AppButton>
  </div>
</template>
