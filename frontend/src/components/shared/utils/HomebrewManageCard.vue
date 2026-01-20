<script setup lang="ts">
import { Card, CardHeader, CardTitle, CardContent, CardFooter } from '@/components/ui/card'
import AppButton from '@/components/shared/AppButton.vue'

// Definição da prop 'item'
defineProps<{
  item: {
    id: number
    nome: string
    descricao?: string
    label: string // Ex: "Raça", "Classe"
    tipo: string  // Ex: "raca", "classe"
  }
}>()

const emit = defineEmits<{
  (e: 'edit', item: any): void
  (e: 'delete', item: any): void
}>()
</script>

<template>
  <Card class="group relative flex flex-col justify-between h-full border-t-4 border-t-wine-red dark:border-t-off-white hover:shadow-md transition-all duration-300 bg-card text-card-foreground overflow-hidden">

    <CardHeader class="p-4 space-y-2">
      <div class="flex justify-between items-start gap-2">
        <CardTitle class="text-lg font-bold text-wine-red dark:text-off-white truncate leading-tight flex-1">
          {{ item.nome }}
        </CardTitle>

        <span class="text-[10px] uppercase font-bold bg-wine-red/10 dark:bg-off-white/10 text-wine-red dark:text-off-white px-2 py-1 rounded shrink-0 tracking-wider">
          {{ item.label }}
        </span>
      </div>
    </CardHeader>

    <CardContent class="p-4 pt-0 text-sm text-muted-foreground flex-1">
      <p v-if="item.descricao" class="line-clamp-3 font-medium text-foreground/70">
        {{ item.descricao }}
      </p>
      <span v-else class="italic opacity-60">Sem descrição definida.</span>
    </CardContent>

    <CardFooter class="p-4 pt-0 mt-auto flex gap-2">
      <AppButton
        variant="destructive-ghost"
        size="icon"
        class="shrink-0"
        @click.stop="emit('delete', item)"
        title="Excluir"
      >
        <font-awesome-icon icon="fa-solid fa-trash" />
      </AppButton>

      <AppButton
        variant="secondary"
        size="sm"
        class="flex-1"
        @click="emit('edit', item)"
      >
        <template #icon-left>
          <font-awesome-icon icon="fa-solid fa-pen-to-square" />
        </template>
        Editar
      </AppButton>
    </CardFooter>

  </Card>
</template>
