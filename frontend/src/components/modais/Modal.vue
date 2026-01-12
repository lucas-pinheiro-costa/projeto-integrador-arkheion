<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter
} from '@/components/ui/dialog'
import logomarca from '@/assets/logomarca.svg'
import logomarcaEscuro from '@/assets/logomarca_escuro.svg'

// Props para tornar o modal reutilizável
const props = defineProps<{
  open: boolean
  title?: string
  description?: string
  maxWidth?: string
}>()

const emit = defineEmits(['update:open'])
const isDark = ref(false)
let observer: MutationObserver | null = null

onMounted(() => {
  isDark.value = document.documentElement.classList.contains('dark')
  observer = new MutationObserver(() => {
    isDark.value = document.documentElement.classList.contains('dark')
  })
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] })
})

onUnmounted(() => observer?.disconnect())

const currentLogo = computed(() => (isDark.value ? logomarcaEscuro : logomarca))
</script>

<template>
  <Dialog :open="open" @update:open="(val) => emit('update:open', val)">
    <DialogContent
      :class="[
        'flex flex-col gap-0 p-0 border-wine-red/20 dark:border-wine-red/40',
        props.maxWidth || 'sm:max-w-[500px]'
      ]"
    >

      <div class="flex justify-center items-center py-4 border-b border-wine-red/10 bg-muted/10 shrink-0">
        <img :src="currentLogo" alt="Arkheion" class="h-8 transition-all duration-300" />
      </div>

      <DialogHeader v-if="title || description" class="px-6 pt-5 pb-2 shrink-0 flex flex-col items-center text-center">
        <DialogTitle v-if="title" class="text-xl font-bold text-wine-red dark:text-off-white font-title text-center">
          {{ title }}
        </DialogTitle>
        <DialogDescription v-if="description" class="mt-2 text-center">
          {{ description }}
        </DialogDescription>
      </DialogHeader>

      <div class="px-6 py-4 max-h-[70vh] overflow-y-auto custom-scrollbar">
        <slot />
      </div>

      <DialogFooter v-if="$slots.footer" class="px-6 py-4 border-t border-border bg-muted/30 shrink-0">
        <slot name="footer" />
      </DialogFooter>

    </DialogContent>
  </Dialog>
</template>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: rgba(120, 120, 120, 0.2);
  border-radius: 20px;
}
.dark .custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: rgba(255, 255, 255, 0.2);
}
</style>
