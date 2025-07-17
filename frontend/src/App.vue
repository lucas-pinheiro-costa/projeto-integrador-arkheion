<script setup lang="ts">
import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
  <!-- Navbar fixa no topo -->
  <nav class="navbar is-light is-fixed-top" role="navigation" aria-label="main navigation">
    <div class="container">
      <div class="navbar-brand">
        <RouterLink to="/" class="navbar-item">
          <strong>Arkheion</strong>
        </RouterLink>
      </div>

      <div class="navbar-menu">
        <div class="navbar-start">
          <RouterLink to="/" class="navbar-item">Home</RouterLink>
          <RouterLink to="/about" class="navbar-item">About</RouterLink>
          <RouterLink to="/ficha/5" class="navbar-item">Ficha de Teste</RouterLink>
        </div>
      </div>
    </div>
  </nav>

  <main class="main-content">
    <RouterView />
  </main>
</template>


