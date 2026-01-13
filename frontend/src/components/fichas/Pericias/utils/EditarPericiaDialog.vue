<script setup lang="ts">
import { ref, watch } from 'vue'
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogFooter,
  DialogDescription
} from '@/components/ui/dialog'
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Switch } from '@/components/ui/switch'
import { Button } from '@/components/ui/button'

// Interfaces
interface Atributo {
  id: number
  atributo?: { nome: string }
}

interface Pericia {
  id: number
  pericia: { nome: string }
  treinado: boolean | number
  bonus_adicional: number
  valor_calculado?: number
  atributo_chave?: Array<{ id: number }>
}

const props = defineProps<{
  isOpen: boolean
  pericia: Pericia | null
  atributosDisponiveis: Atributo[]
}>()

const emit = defineEmits(['close', 'save'])

const bonusLocal = ref(0)
const treinadoLocal = ref(false)
const atributoIdSelecionado = ref<string>('')

const NOMES_PERICIAS: Record<string, string> = {
  'acr': 'Acrobacia', 'ade': 'Adestramento', 'atl': 'Atletismo', 'atu': 'Atuação',
  'cav': 'Cavalgar', 'con': 'Conhecimento', 'cur': 'Cura', 'dip': 'Diplomacia',
  'eng': 'Enganação', 'for': 'Fortitude', 'fur': 'Furtividade', 'gue': 'Guerra',
  'ini': 'Iniciativa', 'int': 'Intimidação', 'inu': 'Intuição', 'inv': 'Investigação',
  'jog': 'Jogatina', 'lad': 'Ladinagem', 'lut': 'Luta', 'mis': 'Misticismo',
  'nob': 'Nobreza', 'ofi': 'Ofício', 'per': 'Percepção', 'pil': 'Pilotagem',
  'pon': 'Pontaria', 'ref': 'Reflexos', 'rel': 'Religião', 'sob': 'Sobrevivência',
  'von': 'Vontade'
}

watch(() => props.pericia, (newVal) => {
  if (newVal) {
    bonusLocal.value = newVal.bonus_adicional || 0
    // Garante conversão para booleano real ao abrir
    treinadoLocal.value = !!newVal.treinado

    if (newVal.atributo_chave && newVal.atributo_chave.length > 0) {
      atributoIdSelecionado.value = String(newVal.atributo_chave[0].id)
    } else {
      atributoIdSelecionado.value = ''
    }
  }
}, { immediate: true })

function handleClose(val: boolean) {
  if (!val) emit('close')
}

function handleSave() {
  if (!props.pericia) return

  emit('save', {
    pericia: props.pericia,
    bonus: bonusLocal.value,
    treinado: treinadoLocal.value,
    atributoId: atributoIdSelecionado.value ? Number(atributoIdSelecionado.value) : null
  })
  emit('close')
}
</script>

<template>
  <Dialog :open="isOpen" @update:open="handleClose">
    <DialogContent class="sm:max-w-[400px] bg-card text-card-foreground border-border p-6">

      <DialogHeader>
        <DialogTitle class="text-xl font-bold">
          {{ pericia?.pericia?.nome ? (NOMES_PERICIAS[pericia.pericia.nome] || pericia.pericia.nome) : 'Editar Perícia' }}
        </DialogTitle>
        <DialogDescription>
          Ajuste os valores desta perícia.
        </DialogDescription>
      </DialogHeader>

      <div class="grid gap-6 py-4" v-if="pericia">

        <div class="flex flex-col gap-2">
          <Label class="text-sm font-medium">Atributo Chave</Label>
          <Select v-model="atributoIdSelecionado">
            <SelectTrigger class="w-full bg-background">
              <SelectValue placeholder="Selecione..." />
            </SelectTrigger>
            <SelectContent>
              <SelectItem
                v-for="attr in atributosDisponiveis"
                :key="attr.id"
                :value="String(attr.id)"
              >
                {{ attr.atributo?.nome?.toUpperCase() }}
              </SelectItem>
            </SelectContent>
          </Select>
        </div>

        <div class="grid grid-cols-2 gap-4">
          <div class="flex flex-col gap-2">
            <Label class="text-sm font-medium">Valor Total</Label>
            <Input
              :model-value="pericia.valor_calculado"
              readonly
              class="w-full bg-muted/50 text-center font-bold text-lg border-muted-foreground/20 cursor-not-allowed"
            />
          </div>

          <div class="flex flex-col gap-2">
            <Label class="text-sm font-medium">Bônus Extra</Label>
            <Input
              type="number"
              v-model.number="bonusLocal"
              class="w-full text-center bg-background border-input"
            />
          </div>
        </div>

        <div class="flex items-center justify-between border rounded-lg p-4 hover:bg-muted/50 transition-colors">
          <div class="flex flex-col gap-1">
            <Label for="treinado-switch" class="cursor-pointer font-medium text-base">
              Treinado
            </Label>
            <span class="text-xs text-muted-foreground">Adiciona bônus de treino</span>
          </div>

          <Switch
            id="treinado-switch"
            v-model:checked="treinadoLocal"
          />
        </div>

      </div>

      <DialogFooter class="flex gap-2 sm:justify-end">
        <Button variant="outline" @click="$emit('close')">Cancelar</Button>
        <Button @click="handleSave">Salvar Alterações</Button>
      </DialogFooter>

    </DialogContent>
  </Dialog>
</template>
