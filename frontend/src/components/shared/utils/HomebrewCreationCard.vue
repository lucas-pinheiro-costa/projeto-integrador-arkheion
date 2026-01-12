<script setup lang="ts">
import { computed } from 'vue'
import { Card, CardHeader, CardTitle, CardContent, CardFooter } from '@/components/ui/card'
import AppButton from '@/components/shared/AppButton.vue'

interface Props {
  type: string
  label: string
  icon: string
  description: string
}

const props = defineProps<Props>()

const emit = defineEmits<{
  (e: 'click', type: string): void
}>()
</script>

<template>
  <Card
    class="group flex flex-col justify-between border-t-4 transition-all duration-300 hover:-translate-y-1 hover:shadow-lg cursor-pointer h-full border-t-zinc-300 dark:border-t-zinc-700 hover:border-t-wine-red dark:hover:border-t-off-white"
    @click="emit('click', type)"
  >
    <CardHeader class="text-center p-4 pb-2">
      <div
        class="mx-auto mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-muted transition-colors group-hover:bg-wine-red/10 dark:group-hover:bg-off-white/10"
      >
        <font-awesome-icon :icon="['fas', icon]" class="h-5 w-5 text-wine-red dark:text-off-white" />
      </div>
      <CardTitle class="text-base font-bold text-foreground">{{ label }}</CardTitle>
    </CardHeader>

    <CardContent class="text-center text-xs text-muted-foreground px-4 pb-4">
      {{ description }}
    </CardContent>

    <CardFooter class="p-4 pt-0 mt-auto">
      <AppButton variant="secondary" :fullWidth="true" size="sm">
        <template #icon-left>
          <font-awesome-icon icon="fa-solid fa-plus" />
        </template>
        Criar
      </AppButton>
    </CardFooter>
  </Card>
</template>
