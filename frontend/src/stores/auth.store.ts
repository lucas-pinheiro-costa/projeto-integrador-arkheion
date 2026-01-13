import authService, { type LoginCredentials, type RegisterData, type User } from '@/services/auth.service'
import { defineStore } from 'pinia'
import { computed, ref } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  // Estado reativo
  const user = ref<User | null>(null)
  const returnUrl = ref<string | null>(null)

  // Computed properties
  const isLoggedIn = computed(() => {
    return authService.isAuthenticated() && !!user.value
  })

  // Inicializar store com dados do localStorage
  function initializeStore() {
    const localUser = authService.getCurrentUserLocal()
    if (localUser && authService.isAuthenticated()) {
      user.value = localUser
    }
  }

  // Actions
  async function login(credentials: LoginCredentials) {
    try {
      const authData = await authService.login(credentials)
      user.value = authData.user
      return authData
    } catch (error: any) {
      throw error
    }
  }

  async function register(userData: RegisterData) {
    try {
      const authData = await authService.register(userData)
      user.value = authData.user
      return authData
    } catch (error: any) {
      throw error
    }
  }

  async function loginWithGoogle(googleData: { code: string; redirect_uri?: string }) {
    try {
      const authData = await authService.loginWithGoogle(googleData)
      user.value = authData.user
      return authData
    } catch (error: any) {
      throw error
    }
  }

  async function logout() {
    try {
      await authService.logout()
      user.value = null
      returnUrl.value = null
    } catch (error: any) {
      // Mesmo com erro, limpar dados locais
      user.value = null
      returnUrl.value = null
    }
  }

  async function refreshUserData() {
    try {
      if (authService.isAuthenticated()) {
        const updatedUser = await authService.getCurrentUser()
        user.value = updatedUser
        return updatedUser
      }
    } catch (error: any) {
      // Se falhar, fazer logout
      await logout()
    }
  }

  // Inicializar store
  initializeStore()

  return {
    // Estado
    user,
    returnUrl,

    // Computed
    isLoggedIn,

    // Actions
    login,
    register,
    loginWithGoogle,
    logout,
    refreshUserData,
    initializeStore
  }
})
