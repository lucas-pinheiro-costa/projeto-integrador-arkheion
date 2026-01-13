<script setup lang="ts">
import PericiaCard from './PericiaCard.vue'

defineProps<{
  lista: any[]
}>()

defineEmits(['select'])
</script>

<template>
  <div v-if="lista.length > 0" class="grid grid-cols-2 min-[450px]:grid-cols-3 md:grid-cols-4 lg:grid-cols-3 xl:grid-cols-4 gap-3">
    <PericiaCard
      v-for="(pericia, index) in lista"
      :key="pericia.id || index"
      :pericia="pericia"
      @click="$emit('select', pericia)"
    />
  </div>
  <div v-else class="text-center py-4 text-muted-foreground text-sm">
    Nenhuma perícia encontrada nesta categoria.
  </div>
</template>
