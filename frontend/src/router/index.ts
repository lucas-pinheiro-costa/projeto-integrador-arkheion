import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth.store'
import HomeView from '../views/HomeView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/teste',
      name: 'teste',
      component: () => import('../views/TesteView.vue'),
    },
    {
      path: '/perfil',
      name: 'perfil',
      component: () => import('../views/ProfileView.vue'),
      meta: { requiresAuth: true },
    },
    {
      path: '/homebrew',
      name: 'homebrew',
      component: () => import('../views/HomebrewView.vue'),
      meta: { requiresAuth: true },
    },
    {
      path: '/personagens',
      name: 'personagens',
      component: () => import('../views/PersonagensView.vue'),
      meta: { requiresAuth: true },
    },
    {
      path: '/ficha/:id?',
      name: 'ficha',
      component: () => import('../views/FichaView.vue'),
      meta: { requiresAuth: true },
    },
    {
      path: '/auth/google/callback',
      component: () => import('../components/GoogleCallback.vue'),
      name: 'GoogleCallback'
    }
  ],
})

// Navigation Guard global conforme o README
router.beforeEach(async (to) => {
  console.log('🛡️ Router: Verificando acesso à rota:', to.path)

  // Páginas públicas (não precisam de autenticação)
  const publicPages = ['/', '/auth/google/callback']
  const authRequired = !publicPages.includes(to.path) && to.meta.requiresAuth

  if (authRequired) {
    const authStore = useAuthStore()

    console.log('🔐 Router: Rota protegida, verificando autenticação...')
    console.log('📊 Router: Estado de autenticação:', authStore.isLoggedIn)

    if (!authStore.isLoggedIn) {
      console.log('❌ Router: Usuário não autenticado, redirecionando para home')
      authStore.returnUrl = to.fullPath
      return '/'
    }

    console.log('✅ Router: Usuário autenticado, permitindo acesso')
  }

  console.log('✅ Router: Acesso permitido à rota:', to.path)
})

export default router
