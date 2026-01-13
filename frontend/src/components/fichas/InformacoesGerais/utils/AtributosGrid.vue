<script setup lang="ts">
import { Input } from '@/components/ui/input'

interface AtributoFicha {
  id: number
  valor: number
  atributo?: { nome: string }
}

defineProps<{
  atributos: AtributoFicha[]
}>()

const emit = defineEmits(['update-atributo'])

function onInput(attr: AtributoFicha, valorStr: string) {
  emit('update-atributo', attr, valorStr)
}
</script>

<template>
  <div>
    <h3 class="text-lg font-semibold mb-3">Atributos</h3>
    <div v-if="atributos.length > 0">
      <div class="grid grid-cols-3 sm:grid-cols-6 gap-2">
        <div
          v-for="attr in atributos"
          :key="attr.id"
          class="flex flex-col items-center bg-muted/40 p-2 rounded-lg border border-border"
          :title="`Valor do atributo ${attr.atributo?.nome?.toUpperCase()}`"
        >
          <span class="text-xs font-bold text-muted-foreground mb-1 uppercase">
            {{ attr.atributo?.nome?.substring(0, 3) }}
          </span>
          <Input
            class="h-10 text-center font-bold text-lg border-transparent focus-visible:ring-1 bg-transparent shadow-none px-0"
            type="number"
            :model-value="attr.valor"
            @update:model-value="(val) => onInput(attr, String(val))"
          />
        </div>
      </div>
    </div>
    <div v-else>
      <p class="text-sm text-muted-foreground text-center py-2">
        Nenhum atributo encontrado.
      </p>
    </div>
  </div>
</template>
