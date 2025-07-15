import axios from 'axios';
import { Ficha, Monstro, Mesa } from '@/models';

const apiClient = axios.create({
  baseURL: '/arkheion_api',
  headers: {
    'Content-type': 'application/json',
  },
});

// Interceptors para autenticação futura
/*
apiClient.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
*/

// --- Serviços da API com transformação automática ---

export const fichaService = {
  async buscarPorId(id: number): Promise<Ficha> {
    const response = await apiClient.get(`/personagem/${id}/`);
    return new Ficha(response.data);
  },

  async atualizarPericiaTreino(fichaId: number, periciaId: number, treinado: boolean): Promise<void> {
    await apiClient.post(`/personagem/${fichaId}/update-pericia-treino/`, {
      pericia_id: periciaId,
      treinado: treinado
    });
  },

  async atualizarRecursos(fichaId: number, recursos: { vida_atual?: number, mana_atual?: number }): Promise<void> {
    await apiClient.post(`/personagem/${fichaId}/update-resources/`, recursos);
  },

  async atualizarPericiaBonus(fichaId: number, periciaBaseId: number, bonus: number): Promise<void> {
    await apiClient.post(`/personagem/${fichaId}/update-pericia-bonus/`, {
      pericia_id: periciaBaseId,
      bonus_adicional: bonus
    });
  }
};

export const monstroService = {
  async buscarPorId(id: number): Promise<Monstro> {
    const response = await apiClient.get(`/monstro/${id}/`);
    return new Monstro(response.data); 
  }
};

export const mesaService = {
  async buscarPorId(id: number): Promise<Mesa> {
    const response = await apiClient.get(`/mesa/${id}/`);
    return new Mesa(response.data); 
  }
};

export default apiClient;