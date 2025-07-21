<template>
  <div class="box mt-4">
    <h4 class="title is-5">{{ ataque.nome }}</h4>
    <ul class="is-size-6" style="list-style-type: none; margin-left: 0;">
      <li><strong>Perícia:</strong> {{ ataque.pericia?.nome }}</li>
      <li><strong>Dano:</strong> {{ ataque.dano }} ({{ ataque.tipo_dano }})</li>
    </ul>
    
    <!-- Descrição do ataque (mostra/oculta conforme estado) -->
    <div v-if="mostrarDescricao" class="mt-4">
      <h5 class="title is-6">Descrição:</h5>
      <p class="notification is-light">
        {{ ataque.descricao || 'Nenhuma descrição disponível para este ataque.' }}
      </p>
    </div>
    
    <div class="level" style="margin-top: 20px;">
      <div class="level-left">
        <slot name="botao-esquerda">
          <button class="button is-small is-danger" @click="$emit('excluir', ataque)">
            <span>Excluir ataque</span>
          </button>
        </slot>
      </div>
      <div class="level-right">
        <button 
          class="button is-small is-dark"
          @click="$emit('toggle-descricao', ataque.id)"
        >
          <span>{{ mostrarDescricao ? 'Ocultar descrição' : 'Mostrar descrição' }}</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const props = defineProps({
  ataque: {
    type: Object,
    required: true
  },
  mostrarDescricao: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['toggle-descricao', 'excluir']);
</script>

<style scoped>
/* Estilos específicos para o componente AtaqueItem */
</style>
