<script setup lang="ts">
import { Card, CardHeader, CardTitle, CardContent, CardFooter } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import AppButton from '@/components/shared/AppButton.vue'

// Definição da prop 'item'
// Como o item pode ser Raça, Classe, etc., deixamos genérico ou tipamos a união deles.
// Para facilitar aqui, vou assumir a estrutura que criamos no computed da view.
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
  <Card class="flex flex-col h-full transition-all duration-300 hover:shadow-md border-t-4 border-t-wine-red dark:border-t-off-white">

    <CardHeader class="p-4 pb-2">
      <div class="flex justify-between items-start gap-2">
        <Badge
          variant="outline"
          class="text-[10px] px-2 py-0 h-5 border-muted-foreground/30 text-muted-foreground uppercase tracking-wider"
        >
          {{ item.label }}
        </Badge>

        <AppButton
          variant="ghost"
          size="icon-sm"
          class="h-6 w-6 text-muted-foreground hover:text-destructive -mr-2 -mt-1"
          @click="emit('delete', item)"
          title="Excluir"
        >
          <font-awesome-icon icon="fa-solid fa-trash" class="h-3 w-3" />
        </AppButton>
      </div>

      <CardTitle class="mt-2 text-base font-bold truncate text-wine-red dark:text-off-white">
        {{ item.nome }}
      </CardTitle>
    </CardHeader>

    <CardContent class="flex-1 text-xs text-muted-foreground line-clamp-3 p-4 pt-0">
      {{ item.descricao || 'Sem descrição definida.' }}
    </CardContent>

    <CardFooter class="p-4 pt-0 mt-auto">
      <AppButton
        variant="secondary"
        :fullWidth="true"
        size="sm"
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
