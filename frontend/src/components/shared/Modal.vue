<template>
  <div v-if="isOpen" class="modal is-active">
    <div class="modal-background" @click="close"></div>
    <div class="modal-card">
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
import { watch } from 'vue';

const props = defineProps({
  title: {
    type: String,
    default: 'Modal'
  },
  isOpen: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['close']);

function close() {
  console.log('Modal: fechando via botão de fechar');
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
