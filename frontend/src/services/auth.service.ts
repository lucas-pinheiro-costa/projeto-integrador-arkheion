import axios from 'axios';
import { AUTH_API_URL } from '@/utils/config';

// Cliente HTTP dedicado para autenticação JWT
const authApiClient = axios.create({
  baseURL: AUTH_API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000, // 30 segundos (aumentado para conexões AWS)
});

// Interceptor para adicionar token automaticamente
authApiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    console.error('Erro na requisição:', error);
    return Promise.reject(error);
  }
);

// Interfaces TypeScript
export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  date_joined?: string;
  last_login?: string;
}

export interface LoginCredentials {
  username: string;
  password: string;
}

export interface RegisterData {
  username: string;
  password: string;
  password_confirm: string;
  email: string;
  first_name?: string;
  last_name?: string;
}

export interface GoogleLoginData {
  code: string;
  redirect_uri?: string;
}

export interface LoginResponse {
  access: string;
  refresh: string;
  user: User;
}

export interface RefreshTokenResponse {
  access: string;
}

export interface RegisterResponse {
  user: User;
  access: string;
  refresh: string;
  message: string;
}

// Serviço de Autenticação
const authService = {
  /**
   * Fazer login do usuário
   */
  async login(credentials: LoginCredentials): Promise<LoginResponse> {
    try {
      console.log('🔐 Fazendo login...', { username: credentials.username });
      
      const response = await authApiClient.post('/login/', credentials);
      const authData = response.data;
      
      // Salvar tokens e informações do usuário
      localStorage.setItem('access_token', authData.access);
      localStorage.setItem('refresh_token', authData.refresh);
      localStorage.setItem('userInfo', JSON.stringify(authData.user));
      
      console.log('✅ Login realizado com sucesso!');
      return authData;
    } catch (error: any) {
      console.error('❌ Erro no login:', error.response?.data || error.message);
      throw new Error(error.response?.data?.detail || 'Erro ao fazer login');
    }
  },

  /**
   * Registrar novo usuário
   */
  async register(userData: RegisterData): Promise<RegisterResponse> {
    try {
      console.log('📝 Registrando usuário...', { username: userData.username });
      
      const response = await authApiClient.post('/register/', userData);
      const authData = response.data;
      
      // Salvar tokens e informações do usuário automaticamente
      localStorage.setItem('access_token', authData.access);
      localStorage.setItem('refresh_token', authData.refresh);
      localStorage.setItem('userInfo', JSON.stringify(authData.user));
      
      console.log('✅ Usuário registrado com sucesso!');
      return authData;
    } catch (error: any) {
      console.error('❌ Erro no registro:', error.response?.data || error.message);
      throw new Error(error.response?.data?.detail || 'Erro ao registrar usuário');
    }
  },

  /**
   * Login com Google OAuth2 usando código de autorização
   */
  async loginWithGoogle(googleData: GoogleLoginData): Promise<LoginResponse> {
    try {
      console.log('🔑 Fazendo login com Google...');
      
      // Usar axios diretamente para o endpoint do Google OAuth (não JWT)
      const backendUrl = import.meta.env.VITE_BACKEND_URL || '/arkheion_api';
      const response = await axios.post(`${backendUrl}/auth/google/`, googleData);
      const authData = response.data;
      
      // Salvar tokens e informações do usuário
      localStorage.setItem('access_token', authData.access);
      localStorage.setItem('refresh_token', authData.refresh);
      localStorage.setItem('userInfo', JSON.stringify(authData.user));
      
      console.log('✅ Login com Google realizado com sucesso!');
      return authData;
    } catch (error: any) {
      console.error('❌ Erro no login com Google:', error.response?.data || error.message);
      throw new Error(error.response?.data?.detail || 'Erro ao fazer login com Google');
    }
  },

  /**
   * Fazer logout do usuário
   */
  async logout(): Promise<void> {
    try {
      const refreshToken = localStorage.getItem('refresh_token');
      
      if (refreshToken) {
        console.log('🚪 Fazendo logout...');
        await authApiClient.post('/logout/', { refresh: refreshToken });
        console.log('✅ Logout realizado com sucesso!');
      }
    } catch (error: any) {
      console.warn('⚠️ Erro ao fazer logout no servidor:', error.response?.data || error.message);
    } finally {
      // Sempre limpar dados locais
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('userInfo');
      
      // Redirecionar para login
      window.location.href = '/';
    }
  },

  /**
   * Obter dados do usuário atual
   */
  async getCurrentUser(): Promise<User> {
    try {
      console.log('👤 Obtendo dados do usuário...');
      
      const response = await authApiClient.get('/user/');
      console.log('✅ Dados do usuário obtidos com sucesso!');
      
      // Atualizar informações locais
      localStorage.setItem('userInfo', JSON.stringify(response.data));
      
      return response.data;
    } catch (error: any) {
      console.error('❌ Erro ao obter dados do usuário:', error.response?.data || error.message);
      throw new Error(error.response?.data?.detail || 'Erro ao obter dados do usuário');
    }
  },

  /**
   * Atualizar perfil do usuário
   */
  async updateProfile(userData: {
    email?: string
    first_name?: string
    last_name?: string
    username?: string
  }): Promise<User> {
    try {
      console.log('✏️ Atualizando perfil do usuário...');
      
      const response = await authApiClient.patch('/user/', userData);
      console.log('✅ Perfil atualizado com sucesso!');
      
      // Atualizar informações locais
      localStorage.setItem('userInfo', JSON.stringify(response.data));
      
      return response.data;
    } catch (error: any) {
      console.error('❌ Erro ao atualizar perfil:', error.response?.data || error.message);
      throw new Error(error.response?.data?.detail || 'Erro ao atualizar perfil');
    }
  },

  /**
   * Renovar token de acesso
   */
  async refreshToken(refreshToken: string): Promise<RefreshTokenResponse> {
    try {
      console.log('🔄 Renovando token...');
      
      const backendUrl = import.meta.env.VITE_BACKEND_URL || '/arkheion_api';
      const response = await axios.post(`${backendUrl}/auth/jwt/token/refresh/`, {
        refresh: refreshToken
      });
      
      const newAccessToken = response.data.access;
      localStorage.setItem('access_token', newAccessToken);
      
      console.log('✅ Token renovado com sucesso!');
      return response.data;
    } catch (error: any) {
      console.error('❌ Erro ao renovar token:', error.response?.data || error.message);
      throw new Error(error.response?.data?.detail || 'Erro ao renovar token');
    }
  },

  /**
   * Verificar se token é válido
   */
  async verifyToken(token: string): Promise<boolean> {
    try {
      console.log('🔍 Verificando token...');
      
      const response = await axios.post('/arkheion_api/auth/jwt/token/verify/', {
        token: token
      });
      
      console.log('✅ Token válido!');
      return response.data.valid;
    } catch (error: any) {
      console.error('❌ Token inválido:', error.response?.data || error.message);
      return false;
    }
  },

  /**
   * Verificar se usuário está autenticado
   */
  isAuthenticated(): boolean {
    const token = localStorage.getItem('access_token');
    const userInfo = localStorage.getItem('userInfo');
    return !!(token && userInfo);
  },

  /**
   * Obter usuário do localStorage
   */
  getCurrentUserLocal(): User | null {
    const userInfo = localStorage.getItem('userInfo');
    return userInfo ? JSON.parse(userInfo) : null;
  },

  /**
   * Solicitar reset de senha (placeholder para implementação futura)
   */
  async requestPasswordReset(email: string): Promise<void> {
    console.log('📧 Solicitação de reset de senha para:', email);
    // TODO: Implementar quando houver endpoint no backend
    throw new Error('Funcionalidade não implementada ainda');
  },

  /**
   * Confirmar reset de senha (placeholder para implementação futura)
   */
  async confirmPasswordReset(token: string, newPassword: string): Promise<void> {
    console.log('🔑 Confirmando reset de senha...');
    // TODO: Implementar quando houver endpoint no backend
    throw new Error('Funcionalidade não implementada ainda');
  }
};

// Interceptor para tratamento de erros específicos e refresh automático
authApiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      
      try {
        // Tentar refresh do token
        const refreshToken = localStorage.getItem('refresh_token');
        if (refreshToken) {
          const refreshResponse = await authService.refreshToken(refreshToken);
          
          // Reexecutar requisição original com novo token
          originalRequest.headers.Authorization = `Bearer ${refreshResponse.access}`;
          return authApiClient(originalRequest);
        }
      } catch (refreshError) {
        console.error('Erro ao renovar token:', refreshError);
        // Se refresh falhar, fazer logout
        authService.logout();
      }
    }
    
    // Tratamento granular de erros
    if (error.response?.status === 403) {
      console.error('Acesso negado');
    } else if (error.response?.status === 400) {
      console.error('Dados inválidos:', error.response.data);
    } else if (error.response?.status >= 500) {
      console.error('Erro interno do servidor');
    }
    
    return Promise.reject(error);
  }
);

export default authService;
