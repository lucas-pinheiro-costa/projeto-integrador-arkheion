<script setup lang="ts">
import CriarFichaModal from '@/components/CriarFichaModal.vue'
import UserMenu from '@/components/UserMenu.vue'
import type { Ficha } from '@/models/ficha.model'
import { useAuthStore } from '@/stores/auth.store'
import { computed, ref } from 'vue'
import { RouterLink } from 'vue-router'

const authStore = useAuthStore()
const isLoggedIn = computed(() => authStore.isLoggedIn)
const usuario = computed(() => authStore.user)

// Ref para acessar o UserMenu
const userMenuRef = ref<InstanceType<typeof UserMenu> | null>(null)
// Modal de criação de ficha
const modalCriacaoAberto = ref(false)

function abrirModalLogin() {
  // Chama o método do UserMenu para abrir o modal de autenticação
  if (userMenuRef.value && 'abrirAuthModal' in userMenuRef.value) {
    (userMenuRef.value as any).abrirAuthModal()
  }
}

function abrirModalCriacao() {
  modalCriacaoAberto.value = true
}

function fecharModalCriacao() {
  modalCriacaoAberto.value = false
}

function fichasCriada(novaFicha: Ficha) {
  console.log('Nova ficha criada:', novaFicha)
  fecharModalCriacao()
}

function onLoginSuccess() {
  console.log('✅ HomeView: Login/registro realizado com sucesso!')
}

async function onLogout() {
  console.log('🚪 HomeView: Fazendo logout...')
  await authStore.logout()
}

function onUserUpdated() {
  console.log('🔄 HomeView: Dados do usuário atualizados')
  authStore.refreshUserData()
}
</script>

<template>
  <div class="hero is-danger is-medium">
    <div class="hero-body">
      <div class="container has-text-centered">
        <h1 class="title is-1">
          <strong>Arkheion</strong>
        </h1>
        <p class="subtitle is-3">
          Olá! Aqui você gerencia suas fichas de Tormenta 20!
        </p>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="columns is-vcentered">
        <div class="column is-half">
          <div class="content">
            <h2 class="title is-3">O que é Tormenta 20?</h2>
            <p class="is-size-5">
              <strong>Tormenta 20</strong> é o mais popular sistema de RPG nacional, criado pela 
              <strong>Jambô Editora</strong>. Baseado no universo fantástico de <strong>Arton</strong>, 
              é conhecido por suas regras balanceadas, diversidade de classes e raças, e uma rica mitologia própria.
            </p>
            <p>
              O sistema utiliza dados de 20 lados (d20) e oferece uma experiência completa de RPG 
              medieval fantástico, com elementos únicos como os <strong>Deuses do Panteão</strong>, as diferentes 
              regiões de Arton e criaturas exclusivas do cenário como os temidos <strong>Lefou</strong>.
            </p>
            <div class="notification is-danger is-light">
              <strong>Ideal para:</strong> Iniciantes e veteranos que buscam aventuras épicas 
              em um universo brasileiro rico em detalhes e possibilidades!
            </div>
          </div>
        </div>
        <div class="column is-half">
          <div class="box has-background-light">
            <div class="content has-text-centered">
              <h3 class="title is-4">Principais Características</h3>
              <div class="columns is-multiline is-mobile">
                <div class="column is-half">
                  <div class="has-text-centered mb-3">
                    <span class="icon is-large has-text-danger">
                      <i class="fas fa-users fa-2x"></i>
                    </span>
                    <p><strong>20+ Classes</strong><br><small>únicas e balanceadas</small></p>
                  </div>
                </div>
                <div class="column is-half">
                  <div class="has-text-centered mb-3">
                    <span class="icon is-large has-text-dark">
                      <i class="fas fa-dragon fa-2x"></i>
                    </span>
                    <p><strong>Múltiplas Raças</strong><br><small>com habilidades especiais</small></p>
                  </div>
                </div>
                <div class="column is-half">
                  <div class="has-text-centered mb-3">
                    <span class="icon is-large has-text-danger">
                      <i class="fas fa-magic fa-2x"></i>
                    </span>
                    <p><strong>Sistema de Poderes</strong><br><small>flexível e customizável</small></p>
                  </div>
                </div>
                <div class="column is-half">
                  <div class="has-text-centered mb-3">
                    <span class="icon is-large has-text-dark">
                      <i class="fas fa-globe-americas fa-2x"></i>
                    </span>
                    <p><strong>Cenário Rico</strong><br><small>com lore profunda</small></p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section has-background-white-ter">
    <div class="container">
      <div class="has-text-centered" v-if="!isLoggedIn">
        <h2 class="title is-3">Comece sua Jornada em Arton!</h2>
        <p class="subtitle is-5 mb-5">
          Para criar e gerenciar suas fichas de personagem, você precisa fazer login primeiro.<br>
          <small class="has-text-grey">É rápido, gratuito e você pode começar sua aventura em minutos!</small>
        </p>
        <div class="buttons is-centered">
          <button @click="abrirModalLogin" class="button is-danger is-large is-rounded">
            <span class="icon">
              <i class="fas fa-sign-in-alt"></i>
            </span>
            <span>Entrar / Criar Conta</span>
          </button>
        </div>
        <div class="content is-size-7 has-text-grey mt-4">
          <p><strong>100% Gratuito</strong> • <strong>Dados Seguros</strong> • <strong>Interface Intuitiva</strong></p>
        </div>
      </div>

      <div class="has-text-centered" v-else>
        <h2 class="title is-3">Bem-vindo de volta, {{ usuario?.username }}!</h2>
        <p class="subtitle is-5 mb-5">
          Pronto para continuar suas aventuras em Arton?<br>
          <small class="has-text-grey">Seus personagens estão esperando por você!</small>
        </p>
        <div class="buttons is-centered">
          <RouterLink to="/personagens" class="button is-success is-large is-rounded">
            <span class="icon">
              <i class="fas fa-scroll"></i>
            </span>
            <span>Ver Minhas Fichas</span>
          </RouterLink>
          <button @click="abrirModalCriacao" class="button is-danger is-large is-outlined is-rounded">
            <span class="icon">
              <i class="fas fa-plus"></i>
            </span>
            <span>Criar Nova Ficha</span>
          </button>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="title is-3 has-text-centered mb-6">Funcionalidades do Arkheion</h2>
      <div class="columns is-multiline">
        <div class="column is-one-third">
          <div class="card">
            <div class="card-content has-text-centered">
              <span class="icon is-large has-text-danger">
                <i class="fas fa-user-circle fa-3x"></i>
              </span>
              <h4 class="title is-5">Criação de Personagens</h4>
              <p>Crie personagens completos com todas as classes, raças e poderes de Tormenta 20.</p>
            </div>
          </div>
        </div>
        <div class="column is-one-third">
          <div class="card">
            <div class="card-content has-text-centered">
              <span class="icon is-large has-text-dark">
                <i class="fas fa-dice-d20 fa-3x"></i>
              </span>
              <h4 class="title is-5">Rolagem de Dados</h4>
              <p>Sistema integrado de rolagem com modificadores automáticos baseados na ficha.</p>
            </div>
          </div>
        </div>
        <div class="column is-one-third">
          <div class="card">
            <div class="card-content has-text-centered">
              <span class="icon is-large has-text-danger">
                <i class="fas fa-save fa-3x"></i>
              </span>
              <h4 class="title is-5">Gerenciamento</h4>
              <p>Salve, edite e organize todas as suas fichas em um só lugar.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- UserMenu oculto para acessar o modal de login -->
  <div style="display: none;">
    <UserMenu 
      ref="userMenuRef"
      @loginSuccess="onLoginSuccess"
      @logout="onLogout"
      @userUpdated="onUserUpdated"
    />
  </div>

  <!-- Modal de criação de ficha -->
  <CriarFichaModal
    :isOpen="modalCriacaoAberto"
    @close="fecharModalCriacao"
    @criada="fichasCriada"
  />
</template>

<style scoped>
.card {
  height: 100%;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  border-radius: 8px;
  overflow: hidden;
}

.card:hover {
  transform: translateY(-8px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.hero {
  background: linear-gradient(135deg, #dc3545 0%, #6c1a1d 100%);
  position: relative;
  overflow: hidden;
}

.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="M0 0h100v100H0z" fill="none"/><circle cx="20" cy="20" r="2" fill="rgba(255,255,255,0.1)"/><circle cx="80" cy="40" r="1.5" fill="rgba(255,255,255,0.1)"/><circle cx="40" cy="70" r="1" fill="rgba(255,255,255,0.1)"/><circle cx="70" cy="15" r="1" fill="rgba(255,255,255,0.1)"/></svg>') repeat;
  opacity: 0.3;
  animation: float 20s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-20px) rotate(180deg); }
}

.hero-body {
  position: relative;
  z-index: 1;
}

.title.is-1 {
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
  animation: pulse 2s ease-in-out infinite alternate;
}

@keyframes pulse {
  from { opacity: 0.9; }
  to { opacity: 1; }
}

.buttons .button {
  margin: 0.5rem;
  transition: all 0.3s ease;
  transform: scale(1);
}

.buttons .button:hover {
  transform: scale(1.05);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.buttons .button:active {
  transform: scale(0.98);
}

.box {
  transition: transform 0.2s ease;
  border-radius: 12px;
}

.box:hover {
  transform: scale(1.02);
}

.icon.is-large i {
  transition: transform 0.3s ease;
}

.card:hover .icon.is-large i {
  transform: scale(1.1);
}

.section {
  position: relative;
}

.section:nth-child(even) {
  background: linear-gradient(45deg, #f8f9fa 0%, #e8e9ea 100%);
}

/* Animações suaves para entrada */
.hero, .section {
  animation: fadeInUp 0.6s ease-out forwards;
}

.section:nth-child(2) {
  animation-delay: 0.1s;
}

.section:nth-child(3) {
  animation-delay: 0.2s;
}

.section:nth-child(4) {
  animation-delay: 0.3s;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Responsividade melhorada */
@media (max-width: 768px) {
  .hero .title.is-1 {
    font-size: 2.5rem !important;
  }
  
  .hero .subtitle.is-3 {
    font-size: 1.5rem !important;
  }
  
  .buttons .button {
    margin: 0.25rem;
    width: 100%;
    max-width: 280px;
  }
  
  .card {
    margin-bottom: 1rem;
  }
}

@media (max-width: 480px) {
  .hero .title.is-1 {
    font-size: 2rem !important;
  }
  
  .content .title.is-3 {
    font-size: 1.5rem !important;
  }
  
  .content .is-size-5 {
    font-size: 1rem !important;
  }
}
</style>
