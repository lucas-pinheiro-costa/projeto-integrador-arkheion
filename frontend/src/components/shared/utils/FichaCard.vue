<script setup lang="ts">
import { ref } from 'vue'
import type { Ficha } from '@/models/ficha.model'
import AppButton from '@/components/shared/AppButton.vue'
import { Card, CardFooter, CardHeader, CardTitle } from '@/components/ui/card'

const props = defineProps<{
  ficha: Ficha
}>()

const emit = defineEmits<{
  excluir: [fichaId: number]
  acessar: [fichaId: number]
}>()

const excluindo = ref(false)

async function excluirFicha() {
  const confirmacao = window.confirm('Tem certeza que deseja excluir esta ficha?')
  if (!confirmacao) return

  excluindo.value = true
  try {
    emit('excluir', props.ficha.id)
  } finally {
    excluindo.value = false
  }
}

function acessarFicha() {
  emit('acessar', props.ficha.id)
}
</script>

<template>
  <Card class="group relative flex flex-col justify-between border-t-4 border-t-wine-red hover:shadow-md transition-all duration-300 bg-card text-card-foreground overflow-hidden">

    <CardHeader class="p-4 space-y-2">
      <!-- Nome e Nível na mesma linha -->
      <div class="flex justify-between items-start gap-2">
        <CardTitle class="text-lg font-bold text-wine-red dark:text-off-white truncate leading-tight flex-1">
          {{ ficha.nome }}
        </CardTitle>
        <span class="text-xs font-bold bg-wine-red/10 dark:bg-off-white/10 text-wine-red dark:text-off-white px-2 py-1 rounded shrink-0">
          Nv. {{ ficha.nivel }}
        </span>
      </div>

      <!-- Raça -->
      <div class="text-sm text-muted-foreground">
        <span v-if="ficha.racas && ficha.racas.length > 0" class="font-medium text-foreground/70">
          <span v-for="(raca, index) in ficha.racas" :key="raca.id">
            {{ raca.nome }}<span v-if="index < ficha.racas.length - 1">, </span>
          </span>
        </span>
        <span v-else class="italic opacity-60">Sem raça</span>
      </div>

      <!-- Classes com níveis -->
      <div class="text-sm text-muted-foreground">
        <span v-if="ficha.niveisClasse && ficha.niveisClasse.length > 0">
          <span
            v-for="(nivelClasse, index) in ficha.niveisClasse"
            :key="nivelClasse.id"
            class="font-medium text-foreground/80"
          >
            {{ nivelClasse.classe?.nome }} {{ nivelClasse.nivel }}<span v-if="index < ficha.niveisClasse.length - 1">, </span>
          </span>
        </span>
        <span v-else class="italic opacity-60">Sem classe</span>
      </div>
    </CardHeader>

    <CardFooter class="p-4 pt-0 flex gap-2">
      <AppButton
        @click="excluirFicha"
        :disabled="excluindo"
        variant="destructive-ghost"
        size="icon"
        class="shrink-0"
        title="Excluir"
      >
        <font-awesome-icon v-if="excluindo" icon="fa-solid fa-spinner" spin />
        <font-awesome-icon v-else icon="fa-solid fa-trash" />
      </AppButton>

      <AppButton
        @click="acessarFicha"
        variant="secondary"
        size="sm"
        class="flex-1"
      >
        Acessar Ficha
      </AppButton>
    </CardFooter>
  </Card>
</template>
