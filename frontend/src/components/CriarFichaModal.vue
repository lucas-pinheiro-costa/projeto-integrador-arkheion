<template>
  <!-- ESTE COMPONENTE É ANTIGO, APAGAR DEPOIS -->

  <Modal :isOpen="isOpen" :title="'Criar Ficha'" size="large" @close="fecharModal">
    <form @submit.prevent="criarFicha">
      <div class="columns is-multiline">
        <!-- Nome -->
        <div class="column is-half">
          <div class="field">
            <label class="title is-5">Nome</label>
            <div class="control">
              <input
                v-model="form.nome"
                class="input"
                type="text"
                required
                placeholder="Nome do personagem"
              />
            </div>
          </div>
        </div>

        <!-- Toggle Homebrew -->
        <div class="column is-half">
          <div class="field">
            <label class="title is-5">Opções</label>
            <div class="control">
              <label class="checkbox">
                <input v-model="incluirHomebrew" type="checkbox">
                <span class="ml-2">Incluir conteúdo Homebrew</span>
              </label>
              <p class="help">Marque para ver raças, classes e outros elementos criados pela comunidade</p>
            </div>
          </div>
        </div>
      </div>

      <div class="columns is-multiline">
        <!-- Divindade -->
        <div class="column is-half">
          <div class="field">
            <label class="title is-5">Divindade</label>
            <div class="control">
              <div class="select is-fullwidth">
                <select v-model="form.divindade">
                  <option value="">Selecione uma divindade</option>
                  <option
                    v-for="divindade in divindadesFiltradas"
                    :key="divindade.id"
                    :value="divindade.id"
                  >
                    {{ divindade.nome }} <span v-if="divindade.homebrew">(Homebrew)</span>
                  </option>
                </select>
              </div>
            </div>
          </div>
        </div>
      </div>

      <hr />

      <!-- Raça -->
      <div class="field">
        <label class="title is-5">Raça</label>
        <div class="control">
          <div class="select is-fullwidth">
            <select v-model="form.raca" required>
              <option value="">Selecione uma raça</option>
              <option v-for="raca in racasFiltradas" :key="raca.id" :value="raca.id">
                {{ raca.nome }} <span v-if="raca.homebrew">(Homebrew)</span>
              </option>
            </select>
          </div>
        </div>
      </div>

      <hr />

      <!-- Origem -->
      <div class="field">
        <label class="title is-5">Origem</label>
        <div class="control">
          <div class="select is-fullwidth">
            <select v-model="form.origem" required>
              <option value="">Selecione uma origem</option>
              <option v-for="origem in origensFiltradas" :key="origem.id" :value="origem.id">
                {{ origem.nome }} <span v-if="origem.homebrew">(Homebrew)</span>
              </option>
            </select>
          </div>
        </div>
      </div>

      <hr />

      <!-- Classe -->
      <div class="field">
        <label class="title is-5">Classe</label>
        <div class="control">
          <div class="select is-fullwidth">
            <select v-model="form.classe" required>
              <option value="">Selecione uma classe</option>
              <option v-for="classe in classesFiltradas" :key="classe.id" :value="classe.id">
                {{ classe.nome }} <span v-if="classe.homebrew">(Homebrew)</span>
              </option>
            </select>
          </div>
        </div>
      </div>

      <hr />

      <!-- Atributos -->
      <div class="field">
        <label class="title is-5">Atributos</label>
        <div class="columns">
          <div v-for="atributo in dadosCriacao.atributos" :key="atributo.id" class="column">
            <label class="label">{{ obterNomeAtributo(atributo.nome) }}</label>
            <div class="control">
              <input
                v-model.number="form.atributos[atributo.nome]"
                class="input"
                type="number"
                min="-10"
                max="20"
                required
              />
            </div>
          </div>
        </div>
      </div>
    </form>

    <template #footer>
      <div class="level is-fullwidth">
        <div class="level-left">
          <button
            @click="fecharModal"
            class="button is-medium is-danger is-dark"
            :disabled="criando"
          >
            Cancelar
          </button>
        </div>
        <div class="level-right">
          <button
            @click="criarFicha"
            class="button is-medium is-dark"
            :disabled="criando || !formularioValido"
          >
            {{ criando ? 'Criando...' : 'Criar Ficha' }}
          </button>
        </div>
      </div>
    </template>
  </Modal>
</template>

<script setup lang="ts">
import { ref, reactive, computed, watch } from 'vue'
import { useAuthStore } from '@/stores/auth.store'
import Modal from './shared/Modal.vue'
import { fichaService } from '@/services/api.service'
import type { Ficha } from '@/models/ficha.model'

const props = defineProps<{
  isOpen: boolean
}>()

const emit = defineEmits<{
  close: []
  criada: [ficha: Ficha]
}>()

const criando = ref(false)
const incluirHomebrew = ref(false)
const dadosCriacao = ref<any>({
  racas: [],
  origens: [],
  classes: [],
  atributos: [],
  divindades: [],
})

// Obter usuário logado
const authStore = useAuthStore();
const userId = computed(() => authStore.user?.id);

// Computed properties para filtrar dados com base no homebrew e usuário
const racasFiltradas = computed(() => {
  if (incluirHomebrew.value) {
    return dadosCriacao.value.racas.filter((raca: any) => !raca.homebrew || (raca.homebrew && (!userId.value || raca.dono === userId.value)))
  }
  return dadosCriacao.value.racas.filter((raca: any) => !raca.homebrew)
})

const origensFiltradas = computed(() => {
  if (incluirHomebrew.value) {
    return dadosCriacao.value.origens.filter((origem: any) => !origem.homebrew || (origem.homebrew && (!userId.value || origem.dono === userId.value)))
  }
  return dadosCriacao.value.origens.filter((origem: any) => !origem.homebrew)
})

const classesFiltradas = computed(() => {
  if (incluirHomebrew.value) {
    return dadosCriacao.value.classes.filter((classe: any) => !classe.homebrew || (classe.homebrew && (!userId.value || classe.dono === userId.value)))
  }
  return dadosCriacao.value.classes.filter((classe: any) => !classe.homebrew)
})

const divindadesFiltradas = computed(() => {
  if (incluirHomebrew.value) {
    return dadosCriacao.value.divindades.filter((divindade: any) => !divindade.homebrew || (divindade.homebrew && (!userId.value || divindade.dono === userId.value)))
  }
  return dadosCriacao.value.divindades.filter((divindade: any) => !divindade.homebrew)
})

const form = reactive({
  nome: '',
  divindade: '',
  raca: '',
  origem: '',
  classe: '',
  atributos: {} as Record<string, number>,
})

const formularioValido = computed(() => {
  return (
    form.nome.trim() !== '' &&
    form.raca !== '' &&
    form.origem !== '' &&
    form.classe !== '' &&
    Object.keys(form.atributos).length > 0
  )
})

// Mapeamento dos nomes dos atributos para exibição
const nomesAtributos = {
  for: 'Força',
  des: 'Destreza',
  con: 'Constituição',
  int: 'Inteligência',
  sab: 'Sabedoria',
  car: 'Carisma',
}

function obterNomeAtributo(nome: string): string {
  return nomesAtributos[nome as keyof typeof nomesAtributos] || nome.toUpperCase()
}

// Carregar dados de criação quando o modal abrir
watch(
  () => props.isOpen,
  async (novoValor) => {
    if (novoValor) {
      await carregarDadosCriacao()
      resetarFormulario()
    }
  },
)

async function carregarDadosCriacao() {
  try {
    const dados = await fichaService.obterDadosCriacao()
    dadosCriacao.value = dados

    // Inicializar atributos com valores padrão
    form.atributos = {}
    dados.atributos.forEach((atributo: any) => {
      form.atributos[atributo.nome] = 0
    })
  } catch (error) {
    console.error('Erro ao carregar dados de criação:', error)
    alert('Erro ao carregar dados para criação da ficha. Tente novamente.')
  }
}

function resetarFormulario() {
  form.nome = ''
  form.divindade = ''
  form.raca = ''
  form.origem = ''
  form.classe = ''
  form.atributos = {}
}

async function criarFicha() {
  if (!formularioValido.value) return

  criando.value = true
  try {
    const dadosFicha = {
      nome: form.nome,
      divindade: form.divindade ? Number(form.divindade) : undefined,
      raca: Number(form.raca),
      origem: Number(form.origem),
      classe: Number(form.classe),
      atributos: form.atributos,
    }

    console.log('Dados da ficha a serem enviados:', dadosFicha)
    const novaFicha = await fichaService.criarFicha(dadosFicha)
    console.log('Ficha criada com sucesso:', novaFicha)
    emit('criada', novaFicha)
    fecharModal()
  } catch (error: any) {
    console.error('Erro ao criar ficha:', error)
    console.error('Detalhes do erro:', error.response?.data)
    const mensagem = error.response?.data?.detail || 'Erro ao criar ficha. Tente novamente.'
    alert(mensagem)
  } finally {
    criando.value = false
  }
}

function fecharModal() {
  resetarFormulario()
  emit('close')
}
</script>
