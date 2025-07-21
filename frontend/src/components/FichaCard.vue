<template>
  <div class="column is-one-third">
    <div class="box">
      <article>
        <div class="media">
          <div class="media-content">
            <div class="content">
              <h2 class="title">{{ ficha.nome }}</h2>
              <p>
                <span v-if="ficha.niveisClasse && ficha.niveisClasse.length > 0">
                  <strong v-for="(nivelClasse, index) in ficha.niveisClasse" :key="nivelClasse.id">
                    {{ nivelClasse.classe?.nome
                    }}{{ index < ficha.niveisClasse.length - 1 ? ', ' : '' }}
                  </strong>
                </span>
                <strong v-else>Sem classes associadas</strong>
                <strong> | Nível {{ ficha.nivel }}</strong>
                <br />
              </p>
            </div>
          </div>
        </div>

        <div class="level">
          <div class="level-left">
            <div class="buttons">
              <button
                @click="excluirFicha"
                class="button is-danger is-dark is-small"
                :disabled="excluindo"
              >
                {{ excluindo ? 'Excluindo...' : 'Excluir ficha' }}
              </button>
            </div>
          </div>

          <div class="level-right">
            <div class="buttons">
              <button @click="acessarFicha" class="button is-dark is-small">Acessar ficha</button>
            </div>
          </div>
        </div>
      </article>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import type { Ficha } from '@/models/ficha.model'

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
