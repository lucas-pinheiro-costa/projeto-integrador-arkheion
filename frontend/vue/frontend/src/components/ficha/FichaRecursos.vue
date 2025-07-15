<template>
  <div>
    <strong class="title is-6">Vida e Mana:</strong>
    
    <!-- Controle de Vida -->
    <div class="column has-text-centered">
      <strong>Vida</strong>
      <div class="custom-bar-red">
        <button @click="$emit('alterarValor', 'vida_atual', -5)">&laquo;</button>
        <button @click="$emit('alterarValor', 'vida_atual', -1)">&lsaquo;</button>
        
        <input 
          class="input is-transparent" 
          type="number" 
          :value="vidaAtual"
          @input="onVidaChange">
            
        <p class="mx-2">/</p>
        <input class="input is-transparent" type="number" :value="vidaMaxima" readonly>
        <button @click="$emit('alterarValor', 'vida_atual', 1)">&rsaquo;</button>
        <button @click="$emit('alterarValor', 'vida_atual', 5)">&raquo;</button>
      </div>
    </div>
    
    <!-- Controle de Mana -->
    <div class="column has-text-centered">
      <strong>Mana</strong>
      <div class="custom-bar-blue">
        <button @click="$emit('alterarValor', 'mana_atual', -5)">&laquo;</button>
        <button @click="$emit('alterarValor', 'mana_atual', -1)">&lsaquo;</button>
        
        <input 
          class="input is-transparent" 
          type="number" 
          :value="manaAtual"
          @input="onManaChange">
            
        <p class="mx-2">/</p>
        <input class="input is-transparent" type="number" :value="manaMaxima" readonly>
        <button @click="$emit('alterarValor', 'mana_atual', 1)">&rsaquo;</button>
        <button @click="$emit('alterarValor', 'mana_atual', 5)">&raquo;</button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Props {
  vidaAtual: number
  vidaMaxima: number
  manaAtual: number
  manaMaxima: number
}

interface Emits {
  alterarValor: [campo: 'vida_atual' | 'mana_atual', valor: number]
  updateVidaAtual: [valor: number]
  updateManaAtual: [valor: number]
  recursoChange: []
}

defineProps<Props>()
const emit = defineEmits<Emits>()

const onVidaChange = (event: Event) => {
  const target = event.target as HTMLInputElement
  const valor = Number(target.value)
  emit('updateVidaAtual', valor)
  emit('recursoChange')
}

const onManaChange = (event: Event) => {
  const target = event.target as HTMLInputElement
  const valor = Number(target.value)
  emit('updateManaAtual', valor)
  emit('recursoChange')
}
</script>

<style scoped>
/* Estilos para os controles de vida e mana */
.custom-bar-red, .custom-bar-blue {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  margin: 10px 0;
  padding: 10px;
  border-radius: 8px;
}

.custom-bar-red {
  background-color: #ffe6e6;
  border: 2px solid #ff4444;
}

.custom-bar-blue {
  background-color: #e6f0ff;
  border: 2px solid #4488ff;
}

.custom-bar-red button, .custom-bar-blue button {
  background: none;
  border: 1px solid #ccc;
  border-radius: 4px;
  padding: 5px 10px;
  cursor: pointer;
  font-weight: bold;
  transition: all 0.2s;
}

.custom-bar-red button:hover {
  background-color: #ff4444;
  color: white;
  border-color: #ff4444;
}

.custom-bar-blue button:hover {
  background-color: #4488ff;
  color: white;
  border-color: #4488ff;
}

.custom-bar-red input, .custom-bar-blue input {
  width: 60px;
  text-align: center;
  border: 1px solid #ccc;
  border-radius: 4px;
  padding: 5px;
}

.custom-bar-red .mx-2, .custom-bar-blue .mx-2 {
  font-weight: bold;
  font-size: 1.2em;
  margin: 0 5px;
}

/* Responsive adjustments */
@media (max-width: 768px) {
  .custom-bar-red, .custom-bar-blue {
    flex-wrap: wrap;
    gap: 3px;
  }
}
</style>
