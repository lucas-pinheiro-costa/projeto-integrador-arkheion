<script setup lang="ts">
import { computed } from 'vue'
import Modal from '@/components/modais/Modal.vue'
import { Label } from '@/components/ui/label'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import AppButton from '@/components/shared/AppButton.vue'

// Definição dos tipos aceitos
type HomebrewType = 'raca' | 'origem' | 'divindade' | 'classe' | 'habilidade' | 'ataque' | null

const props = defineProps<{
  isOpen: boolean
  type: HomebrewType
  modelValue: any // O objeto sendo editado
  loading?: boolean
}>()

const emit = defineEmits<{
  (e: 'update:isOpen', value: boolean): void
  (e: 'close'): void
  (e: 'save', type: string): void
  (e: 'update:modelValue', value: any): void
}>()

// Computed para título dinâmico
const modalTitle = computed(() => {
  const titles: Record<string, string> = {
    raca: 'Criar Nova Raça',
    origem: 'Criar Nova Origem',
    divindade: 'Criar Nova Divindade',
    classe: 'Criar Nova Classe',
    habilidade: 'Criar Nova Habilidade',
    ataque: 'Criar Novo Ataque'
  }
  return props.type ? titles[props.type] : 'Criar Homebrew'
})

// Controle bidirecional dos dados
const form = computed({
  get: () => props.modelValue,
  set: (val) => emit('update:modelValue', val)
})

function handleUpdateOpen(val: boolean) {
  emit('update:isOpen', val)
  if (!val) emit('close')
}

function handleSave() {
  if (props.type) emit('save', props.type)
}
</script>

<template>
  <Modal
    :open="isOpen"
    @update:open="handleUpdateOpen"
    :title="modalTitle"
    maxWidth="sm:max-w-[600px]"
  >
    <div class="space-y-4" v-if="form">

      <div class="space-y-2">
        <Label>Nome *</Label>
        <Input v-model="form.nome" placeholder="Ex: Elfo do Deserto" />
      </div>

      <div class="space-y-2">
        <Label>Descrição</Label>
        <Textarea v-model="form.descricao" placeholder="Descreva os detalhes..." class="min-h-[100px]" />
      </div>

      <template v-if="type === 'divindade'">
        <div class="space-y-2">
          <Label>Símbolo</Label>
          <Input v-model="form.simbolo" placeholder="Ex: Um sol negro" />
        </div>
        <div class="space-y-2">
          <Label>Obrigações</Label>
          <Textarea v-model="form.obrigacoes" placeholder="O que os devotos devem fazer?" />
        </div>
        <div class="space-y-2">
          <Label>Restrições</Label>
          <Textarea v-model="form.restricoes" placeholder="O que é proibido?" />
        </div>
      </template>

      <template v-if="type === 'classe'">
        <div class="grid grid-cols-2 gap-4">
          <div class="space-y-2">
            <Label>Vida Base</Label>
            <Input type="number" v-model.number="form.vida_base" />
          </div>
          <div class="space-y-2">
            <Label>Vida por Nível</Label>
            <Input type="number" v-model.number="form.vida_por_nivel" />
          </div>
          <div class="space-y-2">
            <Label>Mana Base</Label>
            <Input type="number" v-model.number="form.mana_base" />
          </div>
          <div class="space-y-2">
            <Label>Mana por Nível</Label>
            <Input type="number" v-model.number="form.mana_por_nivel" />
          </div>
        </div>
      </template>

      <template v-if="type === 'habilidade'">
          <div class="grid grid-cols-2 gap-4">
            <div class="space-y-2">
              <Label>Nível Necessário</Label>
              <Input type="number" v-model.number="form.nivel_habilidade" />
            </div>
            <div class="flex items-center space-x-2 pt-8">
              <input type="checkbox" id="ativa" v-model="form.ativo" class="h-4 w-4 rounded border-gray-300 text-wine-red focus:ring-wine-red" />
              <Label htmlFor="ativa" class="font-normal cursor-pointer">Habilidade Ativa</Label>
            </div>
          </div>

          <div class="p-3 bg-muted/30 rounded-md text-sm text-muted-foreground mt-2">
            <font-awesome-icon icon="fa-solid fa-circle-info" class="mr-2"/>
            Para vincular a uma raça ou classe específica, edite após criar.
          </div>
      </template>

      <template v-if="type === 'ataque'">
        <div class="grid grid-cols-2 gap-4">
          <div class="space-y-2">
            <Label>Dano</Label>
            <Input v-model="form.dano" placeholder="Ex: 2d6+2" />
          </div>
          <div class="space-y-2">
            <Label>Resistência</Label>
            <Input v-model="form.resistencia" placeholder="Ex: Fortitude CD 15" />
          </div>
        </div>
      </template>
    </div>

    <template #footer>
      <div class="flex justify-end gap-2 w-full">
        <AppButton variant="ghost" @click="handleUpdateOpen(false)" :disabled="loading">
          Cancelar
        </AppButton>
        <AppButton @click="handleSave" :loading="loading">
          <template #icon-left>
            <font-awesome-icon icon="fa-solid fa-floppy-disk" />
          </template>
          Salvar
        </AppButton>
      </div>
    </template>
  </Modal>
</template>
