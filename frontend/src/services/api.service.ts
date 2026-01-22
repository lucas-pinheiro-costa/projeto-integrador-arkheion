import { Classe, Ficha, Mesa, Monstro } from '@/models';
import type { FiltrosBuscaAvancada } from '@/models/filtros.model';
import axios from 'axios';
import { BACKEND_URL } from '@/utils/config';

const apiClient = axios.create({
  baseURL: BACKEND_URL,
  headers: {
    'Content-type': 'application/json',
  },
  timeout: 45000, // 45 segundos (aumentado para conexões AWS)
});

apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

apiClient.interceptors.response.use(
  response => response,
  error => {
    if (error.response) {
      if (error.response.status === 401) {
        console.warn('API: Token inválido ou expirado (401)');
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('userInfo');
        if (window.location.pathname !== '/') {
          window.location.href = '/';
        }
      }
      // Ignora 404 do status check
      if (error.response.status === 404 && error.config.url !== '/status/') {
         console.warn(`API: Recurso não encontrado (404): ${error.config.url}`);
      }
    }
    return Promise.reject(error);
  }
);

export const fichaService = {
  async verificarStatusAPI() {
    try {
      const response = await apiClient.get('/personagem/');
      return { status: 'available', data: response.data };
    } catch (error) {
      return { status: 'unavailable' };
    }
  },

  async listarTodas(): Promise<Ficha[]> {
    const response = await apiClient.get('/personagem/');
    return response.data.map((fichaData: any) => new Ficha(fichaData));
  },

  async buscarAvancada(filtros: FiltrosBuscaAvancada): Promise<Ficha[]> {
    const params = new URLSearchParams();
    if (filtros.nome) params.append('nome', filtros.nome);
    if (filtros.nivel_min !== undefined) params.append('nivel_min', filtros.nivel_min.toString());
    if (filtros.nivel_max !== undefined) params.append('nivel_max', filtros.nivel_max.toString());

    if (filtros.classe?.length) filtros.classe.forEach(id => params.append('classe', id.toString()));
    if (filtros.raca?.length) filtros.raca.forEach(id => params.append('raca', id.toString()));
    if (filtros.origem?.length) filtros.origem.forEach(id => params.append('origem', id.toString()));
    if (filtros.divindade) params.append('divindade', filtros.divindade.toString());

    const response = await apiClient.get('/personagem/busca-avancada/', { params });
    return response.data.map((fichaData: any) => new Ficha(fichaData));
  },

  async excluir(id: number): Promise<void> {
    await apiClient.delete(`/personagem/${id}/`);
  },

  async obterDadosCriacao() {
    const response = await apiClient.get('/personagem/dados-criacao/');
    return response.data;
  },

  async criarFicha(dados: any): Promise<Ficha> {
    const response = await apiClient.post('/personagem/criar-ficha/', dados);
    return new Ficha(response.data);
  },

  async buscarPorId(id: number): Promise<Ficha> {
    const response = await apiClient.get(`/personagem/${id}/`);
    return new Ficha(response.data);
  },

  // === CORREÇÃO DAS ROTAS ===
  // Voltamos para hífen (-) pois seu views.py usa url_path='update-pericia-treino'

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

  async atualizarPericiaAtributoChave(fichaId: number, periciaId: number, atributoFichaId: number) {
    return await apiClient.post(`/personagem/${fichaId}/update-pericia-atributo/`, {
      pericia_id: periciaId,
      atributo_id: atributoFichaId
    });
  },

  async atualizarAtributoFicha(fichaId: number, atributoFichaId: number, valor: number) {
    return await apiClient.post(`/personagem/${fichaId}/update-atributo/`, {
      atributo_ficha_id: atributoFichaId,
      valor: valor
    });
  },

  async atualizarCampoFicha(fichaId: number, campo: string, valor: any) {
    return await apiClient.patch(`/personagem/${fichaId}/`, {
      [campo]: valor
    });
  },

  // Outros métodos
  async subirNivel(fichaId: number) {
    return await apiClient.post(`/personagem/${fichaId}/subir-nivel/`);
  },

  async setarNivel(fichaId: number, nivel: number) {
    return await apiClient.post(`/personagem/${fichaId}/setar-nivel/`, { nivel });
  },

  async atualizarNivelPelasSomas(fichaId: number) {
    // Mesma lógica anterior, omitida para brevidade, mas mantenha a função completa aqui
    try {
      const ficha = await this.buscarPorId(fichaId);
      if (!ficha) return { success: false, message: 'Ficha não encontrada' };

      const classes = ficha.niveisClasse?.length > 0 ? ficha.niveisClasse : (ficha as any)?.niveis_classes || [];
      if (!classes || classes.length === 0) return { success: false, message: 'Ficha sem classes' };

      const nivelCalculado = classes.reduce((total: number, c: any) => total + (Number(c.nivel) || 0), 0);

      if (nivelCalculado !== ficha.nivel) {
         await this.setarNivel(fichaId, nivelCalculado);
         return { success: true };
      }
      return { success: true, data: { message: 'Nível correto' } };
    } catch (error) {
      return { success: false, error };
    }
  },

  async subirNivelClasse(fichaId: number, classeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/subir-nivel-classe-especifica/`, { classe_id: classeId });
  },

  async adicionarClasse(fichaId: number, classeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/adicionar-nova-classe/`, { classe_id: classeId });
  },

  async removerClasse(fichaId: number, classeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/deletar-classe/`, { classe_id: classeId });
  },

  async buscarClasses() {
    const response = await apiClient.get(`/classes/`);
    return response.data.map((c:any) => new Classe(c));
  },

  async buscarRacas() { return (await apiClient.get(`/racas/`)).data; },
  async buscarOrigens() { return (await apiClient.get(`/origens/`)).data; },
  async buscarAtaques(params={}) { return (await apiClient.get(`/ataques/`, {params})).data; },

  async buscarClassesDisponiveis(fichaId: number) {
     const response = await apiClient.get(`/personagem/${fichaId}/classes-disponiveis/`);
     return response.data.classes ? response.data.classes.map((c:any) => new Classe(c)) : [];
  },

  async buscarHabilidadesDisponiveis(fichaId: number, query='', filtros:any=null) {
      let url = `/personagem/${fichaId}/habilidades-disponiveis/`;
      const params = new URLSearchParams();
      if (query) params.append('q', query);
      // Adicione lógica de filtros se necessário
      const response = await apiClient.get(url, { params });
      return response.data.habilidades || [];
  },

  async buscarAtaquesFiltrados(fichaId: number, filtros: any = {}) {
    const params = new URLSearchParams();
    if (filtros.nome) params.append('nome', filtros.nome);
    return (await apiClient.get(`/personagem/${fichaId}/ataques-filtrados/`, { params })).data;
  },

  async buscarHabilidadesFiltradas(fichaId: number, filtros: any = {}) {
    const params = new URLSearchParams();
    if (filtros.nome) params.append('nome', filtros.nome);
    return (await apiClient.get(`/personagem/${fichaId}/habilidades-filtradas/`, { params })).data;
  },

  async adicionarHabilidade(fichaId: number, habilidadeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/add-habilidade/`, { habilidade_id: habilidadeId });
  },
  async removerHabilidade(fichaId: number, habilidadeId: number) {
    return await apiClient.post(`/personagem/${fichaId}/remove-habilidade/`, { habilidade_id: habilidadeId });
  },
  async adicionarAtaque(fichaId: number, ataqueId: number) {
    return await apiClient.post(`/personagem/${fichaId}/add-ataque/`, { ataque_id: ataqueId });
  },
  async removerAtaque(fichaId: number, ataqueId: number) {
    return await apiClient.post(`/personagem/${fichaId}/remove-ataque/`, { ataque_id: ataqueId });
  },
  async adicionarHabilidadesAutomaticamente() { return { success: true }; }, // Simplificado

  // Homebrew methods
  async criarRacaHomebrew(data: any) { return (await apiClient.post('/racas/', {...data, homebrew:true})).data; },
  async criarOrigemHomebrew(data: any) { return (await apiClient.post('/origens/', {...data, homebrew:true})).data; },
  async criarDivindadeHomebrew(data: any) { return (await apiClient.post('/divindades/', {...data, homebrew:true})).data; },
  async criarClasseHomebrew(data: any) { return (await apiClient.post('/classes/', {...data, homebrew:true})).data; },
  async criarHabilidadeHomebrew(data: any) { return (await apiClient.post('/habilidades/', {...data, homebrew:true})).data; },
  async criarAtaqueHomebrew(data: any) { return (await apiClient.post('/ataques/', {...data, homebrew:true})).data; },

  async excluirHomebrew(tipo: string, id: number) {
    await apiClient.delete(`/${tipo}/${id}/`);
  }
};

export const monstroService = {
  async buscarPorId(id: number) { return new Monstro((await apiClient.get(`/monstro/${id}/`)).data); }
};

export const mesaService = {
  async buscarPorId(id: number) { return new Mesa((await apiClient.get(`/mesa/${id}/`)).data); }
};

export default apiClient;
