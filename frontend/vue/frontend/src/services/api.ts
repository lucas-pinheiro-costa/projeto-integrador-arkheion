import axios from 'axios';

const apiClient = axios.create({
  baseURL: '/arkheion_api',
  headers: {
    'Content-type': 'application/json',
  },
});

// Futuramente, você pode adicionar "interceptors" aqui. Eles são funções
// que o Axios executa ANTES de uma requisição ser enviada ou DEPOIS de uma
// resposta ser recebida. É perfeito para adicionar um token de autenticação,
// por exemplo.
/*
apiClient.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
*/

export default apiClient;