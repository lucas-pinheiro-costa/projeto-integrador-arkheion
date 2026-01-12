<script setup lang="ts">
import { computed, ref, watch, onMounted } from 'vue'
import Modal from '@/components/modais/Modal.vue'
import { Label } from '@/components/ui/label'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import AppButton from '@/components/shared/AppButton.vue'
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select'
import { fichaService } from '@/services/api.service' // Usando fichaService para consistência
import { useAuthStore } from '@/stores/auth.store'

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

// Auth store
const authStore = useAuthStore()
const userId = computed(() => authStore.user?.id)

// Opções dinâmicas
type OptionBasic = { id: number | string, nome: string }
const racas = ref<OptionBasic[]>([])
const origens = ref<OptionBasic[]>([])
const classes = ref<OptionBasic[]>([])
const loadingOptions = ref(false)

async function fetchOptions() {
  loadingOptions.value = true
  try {
    // Usando fichaService.obterDadosCriacao para pegar tudo de uma vez
    // Ou as chamadas individuais se preferir
    const dados = await fichaService.obterDadosCriacao()

    racas.value = dados.racas || []
    origens.value = dados.origens || []
    classes.value = dados.classes || []
  } catch (error) {
    console.error("Erro ao buscar opções:", error)
  } finally {
    loadingOptions.value = false
  }
}

onMounted(() => {
  fetchOptions()
})

watch(userId, () => {
  fetchOptions()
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

      <template v-if="type === 'raca'">
        <div class="space-y-2">
          <Label>Nome *</Label>
          <Input v-model="form.nome" placeholder="Ex: Elfo do Deserto" />
        </div>
        <div class="space-y-2">
          <Label>Descrição *</Label>
          <Textarea v-model="form.descricao" placeholder="Descreva os detalhes..." class="min-h-[100px]" />
        </div>
      </template>

      <template v-else-if="type === 'origem'">
        <div class="space-y-2">
          <Label>Nome *</Label>
          <Input v-model="form.nome" placeholder="Ex: Forasteiro" />
        </div>
        <div class="space-y-2">
          <Label>Descrição *</Label>
          <Textarea v-model="form.descricao" placeholder="Descreva os detalhes..." class="min-h-[100px]" />
        </div>
      </template>

      <template v-else-if="type === 'divindade'">
        <div class="space-y-2">
          <Label>Nome *</Label>
          <Input v-model="form.nome" placeholder="Ex: Tenebra" />
        </div>
        <div class="space-y-2">
          <Label>Descrição</Label>
          <Textarea v-model="form.descricao" placeholder="Descrição da divindade..." />
        </div>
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

      <template v-else-if="type === 'classe'">
        <div class="space-y-2">
          <Label>Nome *</Label>
          <Input v-model="form.nome" placeholder="Ex: Guerreiro Arcano" />
        </div>
        <div class="space-y-2">
          <Label>Descrição</Label>
          <Textarea v-model="form.descricao" placeholder="Descrição da classe..." />
        </div>
        <div class="space-y-2">
          <Label>Proficiências *</Label>
          <Textarea v-model="form.proficiencia" placeholder="Ex: Armaduras leves, armas simples..." class="min-h-[60px]" />
        </div>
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

      <template v-else-if="type === 'habilidade'">
        <div class="space-y-2">
          <Label>Nome *</Label>
          <Input v-model="form.nome" placeholder="Ex: Golpe Poderoso" />
        </div>
        <div class="space-y-2">
          <Label>Descrição</Label>
          <Textarea v-model="form.descricao" placeholder="Efeito da habilidade..." class="min-h-[100px]" />
        </div>
        <div class="space-y-2">
          <Label>Origem da Habilidade *</Label>
          <Select v-model="form.origem">
            <SelectTrigger>
              <SelectValue placeholder="Selecione a origem da habilidade" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="rc">Raça</SelectItem>
              <SelectItem value="or">Origem</SelectItem>
              <SelectItem value="cl">Classe</SelectItem>
              <SelectItem value="ge">Geral</SelectItem>
              <SelectItem value="de">Destino</SelectItem>
              <SelectItem value="to">Tormenta</SelectItem>
              <SelectItem value="ou">Outro</SelectItem>
            </SelectContent>
          </Select>
        </div>

        <div v-if="['rc','or','cl'].includes(form.origem) && !loadingOptions" class="space-y-2">
          <Label>
            <template v-if="form.origem==='rc'">Raça Específica</template>
            <template v-else-if="form.origem==='or'">Origem Específica</template>
            <template v-else-if="form.origem==='cl'">Classe Específica</template>
          </Label>
          <Select v-model="form.origem_pers">
            <SelectTrigger>
              <SelectValue placeholder="Selecione uma opção" />
            </SelectTrigger>
            <SelectContent>
              <template v-if="form.origem==='rc'">
                <SelectItem v-for="r in racas" :key="r.id" :value="String(r.id)">{{ r.nome }}</SelectItem>
              </template>
              <template v-else-if="form.origem==='or'">
                <SelectItem v-for="o in origens" :key="o.id" :value="String(o.id)">{{ o.nome }}</SelectItem>
              </template>
              <template v-else-if="form.origem==='cl'">
                <SelectItem v-for="c in classes" :key="c.id" :value="String(c.id)">{{ c.nome }}</SelectItem>
              </template>
            </SelectContent>
          </Select>
        </div>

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
      </template>

      <template v-else-if="type === 'ataque'">
        <div class="space-y-2">
          <Label>Nome *</Label>
          <Input v-model="form.nome" placeholder="Ex: Espadada" />
        </div>
        <div class="space-y-2">
          <Label>Descrição</Label>
          <Textarea v-model="form.descricao" placeholder="Descrição do ataque..." />
        </div>
        <div class="space-y-2">
          <Label>Tipo de Dano *</Label>
          <Select v-model="form.tipo_dano">
            <SelectTrigger>
              <SelectValue placeholder="Selecione o tipo de dano" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="imp">Impacto</SelectItem>
              <SelectItem value="per">Perfuração</SelectItem>
              <SelectItem value="cor">Corte</SelectItem>
              <SelectItem value="men">Mental</SelectItem>
              <SelectItem value="acd">Ácido</SelectItem>
              <SelectItem value="ele">Eletricidade</SelectItem>
              <SelectItem value="esc">Essência</SelectItem>
              <SelectItem value="fog">Fogo</SelectItem>
              <SelectItem value="fri">Frio</SelectItem>
              <SelectItem value="luz">Luz</SelectItem>
              <SelectItem value="tre">Trevas</SelectItem>
              <SelectItem value="ven">Veneno</SelectItem>
            </SelectContent>
          </Select>
        </div>
        <div class="space-y-2">
          <Label>Perícia</Label>
          <Input v-model="form.pericia" placeholder="Nome da perícia" />
        </div>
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
