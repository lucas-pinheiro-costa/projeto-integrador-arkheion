<template>
  <div class="box">
    <!-- Cabeçalho do Personagem -->
    <div class="level">
      <div class="level-left">
        <strong class="title is-5">{{ ficha.nome }} - Nível {{ ficha.nivel }}</strong>
      </div>
    </div>
    
    <ul>
      <li><strong>Raça: </strong>
        <span v-if="ficha.racas.length > 0">{{ ficha.racas[0].nome }}</span>
        <span v-else>Não definida</span>
      </li>
      <li><strong>Origem: </strong>
        <span v-if="ficha.origens.length > 0">{{ ficha.origens[0].nome }}</span>
        <span v-else>Não definida</span>
      </li>
      <li><strong>Classe(s):</strong>
        <span v-if="classesDoPersonagem.length > 0">
          <span v-for="(nc, index) in classesDoPersonagem" :key="nc.id">
            {{ nc.classe?.nome }} (Nível: {{ nc.nivel }}){{ index < classesDoPersonagem.length - 1 ? ', ' : '' }}
          </span>
        </span>
        <span v-else>Nenhuma</span>
      </li>
      <li><strong>Divindade:</strong> {{ ficha.divindade?.nome || 'Nenhuma' }}</li>
    </ul>
    
    <hr>
    
    <!-- Atributos -->
    <div class="level">
      <div class="level-left">
        <strong class="title is-6">Atributos:</strong>
      </div>
    </div>

    <div v-if="atributosFicha?.length > 0">
      <div class="columns mt-1 is-multiline">
        <div class="column is-one-third has-text-centered" v-for="attr in atributosFicha" :key="attr.id">
          <div class="box">
            <span><strong>{{ attr.atributo?.nome?.toUpperCase() }}</strong></span>
            <input class="input has-text-centered" type="number" :value="attr.valor" readonly>
          </div>
        </div>
      </div>
    </div>
    <div v-else>
      <p class="is-size-7 has-text-grey">Nenhum atributo encontrado para esta ficha.</p>
    </div>
    
    <hr>
    
    <!-- Outros Status -->
    <strong class="title is-6">Outros:</strong>
    <div class="columns">
      <div class="column is-half">
        <strong>Deslocamento</strong>
        <input class="input is-small" type="text" :value="ficha.deslocamento" readonly>
      </div>
      <div class="column is-half">
        <strong>Tamanho</strong>
        <input class="input is-small" type="text" :value="ficha.tamanho" readonly>
      </div>
    </div>
    <div class="columns">
      <div class="column is-half has-text-centered">
        <div class="box">
          <strong>CA</strong>
          <input class="input is-large has-text-centered" type="text" :value="ficha.ca" readonly>
        </div>
      </div>
      <div class="column is-half has-text-centered">
        <div class="box">
          <strong>CD</strong>
          <input class="input is-large has-text-centered" type="text" :value="ficha.cd" readonly>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { Ficha } from '@/models'

interface Props {
  ficha: Ficha
  classesDoPersonagem: any[]
}

const props = defineProps<Props>()

// Computed para atributos da ficha
const atributosFicha = computed(() => {
  return (props.ficha as any)['atributos_ficha'] || []
})
</script>

<style scoped>
.level {
  margin-bottom: 1rem !important;
}

.box {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border-radius: 8px;
}
</style>
