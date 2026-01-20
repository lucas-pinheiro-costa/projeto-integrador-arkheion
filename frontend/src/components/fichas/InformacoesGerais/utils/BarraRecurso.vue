<script setup lang="ts">
import { computed } from 'vue'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'

const props = defineProps<{
  tipo: 'vida' | 'mana'
  atual: number
  maximo: number
  label: string
}>()

const emit = defineEmits(['alterar-delta', 'update:atual', 'salvar'])

const styles = computed(() => {
  if (props.tipo === 'vida') {
    return {
      title: 'text-red-600 dark:text-red-400',
      container: 'border-red-200 bg-red-50 dark:bg-red-950/20 dark:border-red-900',
      btn: 'text-red-700 hover:bg-red-200 hover:text-red-800',
      input: 'text-red-700 dark:text-red-400',
      textMax: 'text-red-900 dark:text-red-100'
    }
  } else {
    return {
      title: 'text-blue-600 dark:text-blue-400',
      container: 'border-blue-200 bg-blue-50 dark:bg-blue-950/20 dark:border-blue-900',
      btn: 'text-blue-700 hover:bg-blue-200 hover:text-blue-800',
      input: 'text-blue-700 dark:text-blue-400',
      textMax: 'text-blue-900 dark:text-blue-100'
    }
  }
})

function alterar(delta: number) {
  emit('alterar-delta', delta)
}

function onInput(valor: string | number) {
  const num = typeof valor === 'string' ? parseInt(valor) : valor
  if (!isNaN(num)) {
    emit('update:atual', num)
    emit('salvar')
  }
}
</script>

<template>
  <div class="space-y-1">
    <div class="flex justify-between items-end">
      <strong class="text-sm" :class="styles.title">{{ label }}</strong>
      <span class="text-xs text-muted-foreground">Máximo: {{ maximo }}</span>
    </div>

    <div class="flex items-center gap-1 p-1 rounded-md border" :class="styles.container">
      <div class="flex gap-1">
        <Button size="icon" variant="ghost" class="h-8 w-8" :class="styles.btn" @click="alterar(-5)" title="-5">
          <span class="font-bold">«</span>
        </Button>
        <Button size="icon" variant="ghost" class="h-8 w-8" :class="styles.btn" @click="alterar(-1)" title="-1">
          <span class="font-bold">‹</span>
        </Button>
      </div>

      <div class="flex-1 flex items-center justify-center font-bold gap-1" :class="styles.textMax">
        <Input
          class="h-8 w-16 text-center p-0 border-none bg-transparent shadow-none focus-visible:ring-0 text-lg font-bold"
          :class="styles.input"
          type="number"
          :model-value="atual"
          @update:model-value="onInput"
        />
        <span class="text-muted-foreground/50">/</span>
        <span class="w-12 text-center">{{ maximo }}</span>
      </div>

      <div class="flex gap-1">
        <Button size="icon" variant="ghost" class="h-8 w-8" :class="styles.btn" @click="alterar(1)" title="+1">
          <span class="font-bold">›</span>
        </Button>
        <Button size="icon" variant="ghost" class="h-8 w-8" :class="styles.btn" @click="alterar(5)" title="+5">
          <span class="font-bold">»</span>
        </Button>
      </div>
    </div>
  </div>
</template>
