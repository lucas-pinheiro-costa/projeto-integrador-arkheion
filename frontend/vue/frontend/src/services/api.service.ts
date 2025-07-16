import { Classe, Ficha, Mesa, Monstro } from '@/models';
import axios from 'axios';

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

  async atualizarPericiaTreino(fichaId: number, periciaId: number, treinado: boolean) {
    return await apiClient.post(`/personagem/${fichaId}/update-pericia-treino/`, {
      pericia_id: periciaId,
      treinado: treinado
    });
  },

  async atualizarRecursos(fichaId: number, recursos: { vida_atual?: number, mana_atual?: number }) {
    return await apiClient.post(`/personagem/${fichaId}/update-resources/`, recursos);
  },

  async atualizarPericiaBonus(fichaId: number, periciaBaseId: number, bonus: number) {
    return await apiClient.post(`/personagem/${fichaId}/update-pericia-bonus/`, {
      pericia_id: periciaBaseId,
      bonus_adicional: bonus
    });
  },

  async subirNivel(fichaId: number) {
    return await apiClient.post(`/personagem/${fichaId}/subir-nivel/`);
  },
  
  async setarNivel(fichaId: number, nivel: number) {
    return await apiClient.post(`/personagem/${fichaId}/setar-nivel/`, {
      nivel: nivel
    });
  },
  
  async subirNivelClasse(fichaId: number, classeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/subir-nivel-classe-especifica/`, {
      classe_id: classeId
    });
  },
  
  async adicionarClasse(fichaId: number, classeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/adicionar-nova-classe/`, {
      classe_id: classeId
    });
  },
  
  async removerClasse(fichaId: number, classeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/deletar-classe/`, {
      classe_id: classeId
    });
  },
  
  async buscarClasses() {
    const response = await apiClient.get(`/classes/`);
    return response.data.map((classe: any) => new Classe(classe));
  },

  async buscarClassesDisponiveis(fichaId: number) {
    const response = await apiClient.get(`/personagem/${fichaId}/classes-disponiveis/`);
    return response.data.classes.map((classe: any) => new Classe(classe));
  },

  async buscarHabilidadesDisponiveis(fichaId: number, query: string = '') {
    const url = query 
      ? `/personagem/${fichaId}/habilidades-disponiveis/?q=${encodeURIComponent(query)}` 
      : `/personagem/${fichaId}/habilidades-disponiveis/`;
    const response = await apiClient.get(url);
    return response.data.habilidades;
  },

  async adicionarHabilidade(fichaId: number, habilidadeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/add-habilidade/`, {
      habilidade_id: habilidadeId
    });
  },

  async adicionarHabilidadesAutomaticamente(fichaId: number, classeId: number, nivel: number) {
    // Buscar habilidades disponíveis para a ficha
    const habilidades = await this.buscarHabilidadesDisponiveis(fichaId);
    
    // Filtrar habilidades de classe com o nível certo
    const habilidadesParaAdicionar = habilidades.filter((h: any) => 
      h.classe_pers === classeId && 
      h.origem === 'cl' && 
      h.nivel_habilidade === nivel
    );
    
    // Adicionar cada habilidade
    const promises = habilidadesParaAdicionar.map((h: any) => 
      this.adicionarHabilidade(fichaId, h.id)
    );
    
    return await Promise.all(promises);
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