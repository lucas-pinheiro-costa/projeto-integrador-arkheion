import authService from '@/services/auth.service';
import type { NavigationGuardNext, RouteLocationNormalized } from 'vue-router';

export function authGuard(
  to: RouteLocationNormalized,
  from: RouteLocationNormalized,
  next: NavigationGuardNext
) {
  if (authService.isAuthenticated()) {
    // Usuário está autenticado, pode prosseguir
    next();
  } else {
    // Usuário não está autenticado, redirecionar para home
    console.warn('Acesso negado: usuário não autenticado');
    next({ name: 'home' });
  }
}

export default authGuard;
