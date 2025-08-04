import authService, { type LoginCredentials, type RegisterData, type User } from '@/services/auth.service'
import { defineStore } from 'pinia'
import { computed, ref } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  // Estado reativo
  const user = ref<User | null>(null)
  const returnUrl = ref<string | null>(null)
  
  // Não usar router diretamente na store para evitar erros
  // const router = useRouter()
  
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
      console.log('🔐 Store: Iniciando login...', { username: credentials.username })
      
      const authData = await authService.login(credentials)
      user.value = authData.user
      
      console.log('✅ Store: Login realizado com sucesso!')
      
      return authData
    } catch (error: any) {
      console.error('❌ Store: Erro no login:', error.message)
      throw error
    }
  }
  
  async function register(userData: RegisterData) {
    try {
      console.log('📝 Store: Iniciando registro...', { username: userData.username })
      
      const authData = await authService.register(userData)
      user.value = authData.user
      
      console.log('✅ Store: Registro realizado com sucesso!')
      
      return authData
    } catch (error: any) {
      console.error('❌ Store: Erro no registro:', error.message)
      throw error
    }
  }

  async function loginWithGoogle(googleData: { code: string; redirect_uri?: string }) {
    try {
      console.log('🔑 Store: Iniciando login com Google...')
      
      const authData = await authService.loginWithGoogle(googleData)
      user.value = authData.user
      
      console.log('✅ Store: Login com Google realizado com sucesso!')
      
      return authData
    } catch (error: any) {
      console.error('❌ Store: Erro no login com Google:', error.message)
      throw error
    }
  }
  
  async function logout() {
    try {
      console.log('🚪 Store: Iniciando logout...')
      
      await authService.logout()
      user.value = null
      returnUrl.value = null
      
      console.log('✅ Store: Logout realizado com sucesso!')
      
      // authService.logout() já redireciona para /login
    } catch (error: any) {
      console.error('❌ Store: Erro no logout:', error.message)
      // Mesmo com erro, limpar dados locais
      user.value = null
      returnUrl.value = null
      
      // Não redirecionar automaticamente - deixar componente fazer isso
      // await router.push('/login')
      
      console.warn('⚠️ Store: Logout com erro, dados locais limpos')
    }
  }
  
  async function refreshUserData() {
    try {
      if (authService.isAuthenticated()) {
        console.log('🔄 Store: Atualizando dados do usuário...')
        const updatedUser = await authService.getCurrentUser()
        user.value = updatedUser
        console.log('✅ Store: Dados do usuário atualizados!')
        return updatedUser
      }
    } catch (error: any) {
      console.error('❌ Store: Erro ao atualizar dados do usuário:', error.message)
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
