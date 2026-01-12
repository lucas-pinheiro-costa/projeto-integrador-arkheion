<template>
  <div v-if="isOpen" class="modal is-active">
    <div class="modal-background" @click="close"></div>
    <div class="modal-card" :class="modalSizeClass">
      <header class="modal-card-head">
        <p class="modal-card-title">{{ title }}</p>
        <button class="delete" aria-label="close" @click="close"></button>
      </header>
      <section class="modal-card-body">
        <slot></slot>
      </section>
      <footer class="modal-card-foot">
        <slot name="footer">
          <button class="button" @click="close">Fechar</button>
        </slot>
      </footer>
    </div>
  </div>
</template>

<script setup lang="ts">
// ESSE MODAL É ANTIGO, USAR O MODAL DO SHADCN-VUE PARA NOVOS MODAIS

import { computed, watch } from 'vue';

const props = defineProps({
  title: {
    type: String,
    default: 'Modal'
  },
  isOpen: {
    type: Boolean,
    default: false
  },
  size: {
    type: String,
    default: 'default', // default, small, medium, large, full
    validator: (value: string) => ['default', 'small', 'medium', 'large', 'full'].includes(value)
  }
});

// Calcular classe CSS baseada no tamanho
const modalSizeClass = computed(() => {
  switch (props.size) {
    case 'small': return 'is-small';
    case 'medium': return 'is-medium';
    case 'large': return 'is-large';
    case 'full': return 'is-fullwidth';
    default: return '';
  }
});

const emit = defineEmits(['close']);

function close() {
  emit('close');
}

// Para remover scroll do corpo quando modal estiver aberto
watch(() => props.isOpen, (newVal) => {
  if (newVal) {
    document.body.classList.add('is-clipped');
  } else {
    document.body.classList.remove('is-clipped');
  }
});
</script>

<style scoped>
.modal-card.is-small {
  max-width: 400px;
}

.modal-card.is-medium {
  max-width: 640px;
}

.modal-card.is-large {
  max-width: 960px;
  width: 90%;
}

.modal-card.is-fullwidth {
  width: 95%;
  max-width: 1200px;
}
</style>
