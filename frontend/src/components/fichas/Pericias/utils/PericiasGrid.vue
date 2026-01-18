<script setup lang="ts">
import PericiaCard from './PericiaCard.vue'

defineProps<{
  lista: any[]
}>()

defineEmits(['select'])
</script>

<template>
  <div v-if="lista.length > 0" class="grid grid-cols-2 lg:grid-cols-2 xl:grid-cols-3 gap-2">
    <PericiaCard
      v-for="(pericia, index) in lista"
      :key="pericia.id || index"
      :pericia="pericia"
      @click="$emit('select', pericia)"
    />
  </div>
  <div v-else class="text-center py-4 text-muted-foreground text-sm">
    Nenhuma perícia encontrada.
  </div>
</template>
