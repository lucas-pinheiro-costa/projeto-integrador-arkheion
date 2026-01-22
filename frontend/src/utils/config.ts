/**
 * Configuração dinâmica do backend
 * Detecta automaticamente a URL baseada no hostname atual
 */

/**
 * Obtém a URL base do backend de forma dinâmica
 * 
 * Lógica:
 * 1. Se estiver em desenvolvimento (localhost), usa variável de ambiente ou localhost:8000
 * 2. Se estiver em produção, usa o mesmo hostname com porta 30080
 * 3. Isso permite que o IP mude dinamicamente sem rebuild
 */
export function getBackendUrl(): string {
  // Em desenvolvimento (localhost)
  if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
    return import.meta.env.VITE_BACKEND_URL || 'http://localhost:8000/arkheion_api';
  }
  
  // Em produção (AWS)
  // Frontend roda na porta 30173, backend na porta 30080
  const protocol = window.location.protocol; // http: ou https:
  const hostname = window.location.hostname; // ec2-X-X-X-X.compute-1.amazonaws.com
  const backendPort = 30080;
  
  return `${protocol}//${hostname}:${backendPort}/arkheion_api`;
}

/**
 * URL base do backend (calculada dinamicamente)
 */
export const BACKEND_URL = getBackendUrl();

/**
 * URL da API de autenticação
 */
export const AUTH_API_URL = `${BACKEND_URL}/auth/jwt`;

// Log em desenvolvimento
if (import.meta.env.DEV) {
  console.log('🔧 Backend URL (dinâmica):', BACKEND_URL);
  console.log('🔐 Auth API URL:', AUTH_API_URL);
}
