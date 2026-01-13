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
      path: '/ficha/criar',
      name: 'criar-ficha',
      component: () => import('@/views/ficha/CriarFichaView.vue'),
    },
    {
      path: '/auth/google/callback',
      name: 'google-callback',
      component: () => import('@/views/GoogleCallbackView.vue')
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
  ],
})

// Navigation Guard global
router.beforeEach(async (to) => {
  const publicPages = ['/', '/auth/google/callback']
  const authRequired = !publicPages.includes(to.path) && to.meta.requiresAuth

  if (authRequired) {
    const authStore = useAuthStore()

    if (!authStore.isLoggedIn) {
      authStore.returnUrl = to.fullPath
      return '/'
    }
  }
})

export default router
