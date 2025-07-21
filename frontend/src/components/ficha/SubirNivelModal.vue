<template>
  <Modal :is-open="isOpen" title="Subir de Nível" @close="fecharModal">
    <div class="content">
      <p><strong>Personagem:</strong> {{ ficha?.nome }}</p>
      <p><strong>Nível Atual:</strong> {{ ficha?.nivel }}</p>
      <p><strong>Classe(s): </strong>
        <span v-if="classesDoPersonagem.length > 0">
            <span v-for="(nc, index) in classesDoPersonagem" :key="nc.id">
              {{ nc.classe?.nome }} (Nível: {{ nc.nivel }})
              {{ index < classesDoPersonagem.length - 1 ? ', ' : '' }}
            </span>
        </span>
      </p>

      <!-- Opções de subir nível -->
      <div class="tabs is-boxed mb-2">
        <ul>
          <li :class="{'is-active': activeTab === 'subirNivel'}">
            <a @click="activeTab = 'subirNivel'">
              Subir de Nível
            </a>
          </li>
          <li :class="{'is-active': activeTab === 'adicionarClasse'}">
            <a @click="activeTab = 'adicionarClasse'">
              Adicionar Classe
            </a>
          </li>
        </ul>
      </div>
      
      <!-- Tab: Subir Nível -->
      <div v-if="activeTab === 'subirNivel'" class="tab-content">
        <!-- Lista de classes existentes -->
        <div class="box">
          <h3 class="title is-6">Escolha a Classe para Subir de Nível</h3>
          <p class="subtitle is-7">
            {{ classesDoPersonagem.length > 1 ? 'Personagem multiclasse: ' + classesDoPersonagem.length + ' classes' : 'Classe do personagem' }}
          </p>
          <ul>
            <li v-for="nivelClasse in classesDoPersonagem" :key="nivelClasse.id" class="mb-2">
              <div class="level">
                <div class="level-left">
                  <span>{{ nivelClasse.classe?.nome }} (Nível: {{ nivelClasse.nivel }})</span>
                </div>
                <div class="level-right">
                  <button class="button is-primary is-small" @click="subirNivelClasse(nivelClasse)">
                    Subir Nível
                  </button>
                  <button 
                    class="button is-danger is-small ml-2" 
                    @click="confirmarRemoverClasse(nivelClasse)"
                    :disabled="classesDoPersonagem.length <= 1"
                    :title="classesDoPersonagem.length <= 1 ? 'Não é possível remover a única classe do personagem' : ''"
                  >
                    Remover Classe
                  </button>
                </div>
              </div>
            </li>
          </ul>
        </div>
        
        <!-- Removemos as opções de definir nível específico para simplificar a interface -->
      </div>
      
      <!-- Tab: Adicionar Nova Classe -->
      <div v-if="activeTab === 'adicionarClasse'" class="tab-content">
        <div class="field">
          <label class="label">Selecione uma Classe</label>
          <div class="control">
            <div class="select is-fullwidth">
              <select v-model="novaClasseId">
                <option :value="null" disabled>Selecione uma classe</option>
                <option v-for="classe in todasClasses" :key="classe.id" :value="classe.id">
                  {{ classe.nome }}
                </option>
              </select>
            </div>
          </div>
        </div>
        
        <div class="field">
          <div class="control">
            <button 
              class="button is-primary is-fullwidth" 
              :class="{'is-loading': loading}" 
              @click="adicionarNovaClasse"
              :disabled="!novaClasseId"
            >
              Adicionar Classe
            </button>
          </div>
        </div>
      </div>
      
      <!-- Resumo dos efeitos -->
      <!--<div class="notification is-light mt-4">
        <p class="has-text-weight-bold">Efeitos ao Subir de Nível:</p>
        <ul>
          <li>Aumento da vida e mana conforme classes</li>
          <li>Bônus de perícias atualizados</li>
          <li>Novas habilidades disponíveis</li>
        </ul>
      </div>-->

      <!-- Mensagem de erro -->
      <div v-if="erro" class="notification is-danger">
        <button class="delete" @click="erro = ''"></button>
        <strong>Erro:</strong> {{ erro }}
        <p v-if="erro.includes('500')" class="mt-2">
          <small>Parece que ocorreu um erro no servidor. Tente novamente ou contate o administrador do sistema.</small>
        </p>
      </div>
      
      <!-- Diálogo de confirmação para remover classe -->
      <div class="modal" :class="{'is-active': mostrarDialogoRemocao}">
        <div class="modal-background" @click="cancelarRemocao"></div>
        <div class="modal-content">
          <div class="box">
            <h4 class="title is-5">Confirmar remoção</h4>
            <p>Tem certeza que deseja remover a classe <strong>{{ classeParaRemover?.classe?.nome }}</strong>?</p>
            <p class="has-text-danger">Isso removerá {{ classeParaRemover?.nivel }} níveis do personagem.</p>
            
            <div class="buttons is-right mt-4">
              <button class="button" @click="cancelarRemocao">Cancelar</button>
              <button 
                class="button is-danger" 
                :class="{'is-loading': removendoClasse}"
                @click="removerClasse"
              >
                Confirmar Remoção
              </button>
            </div>
          </div>
        </div>
        <button class="modal-close is-large" aria-label="close" @click="cancelarRemocao"></button>
      </div>
    </div>
    
    <template #footer>
      <button class="button" @click="fecharModal">Fechar</button>
    </template>
  </Modal>
</template>

<script setup lang="ts">
import Modal from '@/components/shared/Modal.vue';
import type { Classe, Ficha, NivelClasseFicha } from '@/models';
import { fichaService } from '@/services/api.service';
import { useFichaStore } from '@/stores/ficha.store';
import { computed, nextTick, onMounted, ref, watch } from 'vue';

// Função auxiliar para lidar com erros de API
function tratarErroAPI(error: any): string {
  console.error('Erro na API:', error);
  
  // Extrair mensagem de erro
  if (error.message) {
    return error.message;
  } else if (error.response?.data?.detail) {
    return error.response.data.detail;
  } else if (error.response?.status === 500) {
    return 'Erro interno no servidor. Por favor, tente novamente mais tarde ou contate o administrador.';
  } else {
    return 'Ocorreu um erro inesperado. Por favor, tente novamente.';
  }
}

const props = defineProps<{
  isOpen: boolean;
  ficha?: Ficha;
}>();

const emit = defineEmits<{
  (e: 'close'): void;
  (e: 'nivelAtualizado', dados?: { 
    tipo: string;
    classe: string;
    nivelNovo?: number;
    mensagem: string;
  }): void;
}>();

// Estados
const activeTab = ref('subirNivel');
const loading = ref(false);
const erro = ref('');
const fichaStore = useFichaStore();

// Estado para adicionar nova classe
const novaClasseId = ref<number | null>(null);
const todasClasses = ref<Classe[]>([]);

// Estados para diálogo de remoção de classe
const mostrarDialogoRemocao = ref(false);
const classeParaRemover = ref<NivelClasseFicha | null>(null);
const removendoClasse = ref(false);

// Computed properties
const classesDoPersonagem = computed(() => {
  // Verifica diferentes formatos possíveis dos dados
  // NOTA: O backend pode enviar 'niveis_classes' (com underscore) ou o modelo frontend pode usar 'niveisClasse' (camelCase)
  
  // Primeiro tentamos obter do formato normalizado/processado se existir
  const niveisClasse = props.ficha?.niveisClasse || [];
  
  // Depois tentamos o formato bruto que vem da API
  const niveisClassesAlt = (props.ficha as any)?.niveis_classes || [];
  
  // Também verificamos o atributo niveisClasseFicha_set (formato do ORM do Django)
  const niveisClasseORM = (props.ficha as any)?.nivelclasseficha_set || [];
  
  // Logs de diagnóstico para entender qual formato de dados está disponível
  console.log('Dados disponíveis na ficha:');
  console.log('- props.ficha.niveisClasse:', niveisClasse && niveisClasse.length);
  console.log('- props.ficha.niveis_classes:', niveisClassesAlt && niveisClassesAlt.length);
  console.log('- props.ficha.nivelclasseficha_set:', niveisClasseORM && niveisClasseORM.length);
  
  // Usamos o formato que tiver dados, na ordem de preferência
  const classes = niveisClasse.length > 0 
    ? niveisClasse 
    : (niveisClassesAlt.length > 0 ? niveisClassesAlt : niveisClasseORM);
  
  console.log('Níveis Classe selecionados:', classes);
  console.log('Quantidade de classes:', classes.length);
  
  if (classes.length > 0) {
    console.log('Classes disponíveis:', classes.map((c: any) => `${c.classe?.nome || 'Sem nome'} (Nível ${c.nivel || '?'})`).join(', '));
  } else {
    console.warn('Nenhuma classe encontrada em nenhum dos formatos disponíveis');
  }
  
  return classes;
});

// Computed property para calcular o nível total do personagem
const nivelTotalCalculado = computed(() => {
  // Soma os níveis de todas as classes
  return classesDoPersonagem.value.reduce((total: number, classe: any) => {
    return total + (classe.nivel || 0);
  }, 0);
});

// Não precisamos mais dessa computed property

// Métodos

  async function subirNivelClasse(nivelClasse: NivelClasseFicha | any) {
  if (!props.ficha || !nivelClasse.classe) {
    erro.value = 'Dados da classe incompletos';
    console.error('Erro ao subir nível: classe inválida', nivelClasse);
    return;
  }
  
  loading.value = true;
  erro.value = '';
  
  try {
    console.log(`Subindo nível da classe ${nivelClasse.classe.nome} (ID: ${nivelClasse.classe.id}) de ${nivelClasse.nivel} para ${nivelClasse.nivel + 1}`);
    
    let sucesso = false;
    let response: any = null;
    
    try {
      // Primeiro tentamos o método específico para subir nível da classe
      response = await fichaService.subirNivelClasse(props.ficha.id, nivelClasse.classe.id);
      console.log('Resposta da API ao subir nível:', response);
      sucesso = true;
    } catch (innerError: any) {
      // Log detalhado do erro para diagnóstico
      console.warn('Método específico de subir nível falhou:', innerError);
      console.error('Detalhes do erro:', {
        status: innerError.status || (innerError.response?.status),
        mensagem: innerError.message,
        dados: innerError.data || (innerError.response?.data)
      });
      
      // Se for um erro 500, poderíamos implementar um contorno aqui
      if (innerError.status === 500 || innerError.response?.status === 500) {
        console.warn('Erro 500 detectado, tentando abordagem alternativa...');
        // Por enquanto, ainda estamos propagando o erro
      }
      
      throw innerError;
    }    if (sucesso) {
      // As habilidades agora são adicionadas automaticamente pelo backend
      // Podemos verificar se houve habilidades adicionadas na resposta
      let mensagemHabilidades = '';
      if (response.data?.habilidades_adicionadas && response.data.habilidades_adicionadas.length > 0) {
        const nomeHabilidades = response.data.habilidades_adicionadas.map((h: any) => h.nome).join(', ');
        mensagemHabilidades = ` ${response.data.habilidades_adicionadas.length} habilidade(s) adicionada(s) automaticamente: ${nomeHabilidades}`;
      }
      
      // Verificação adicional via função de habilidades (apenas para log/debug)
      const novoNivel = nivelClasse.nivel + 1; // Incrementa o nível para obter o novo
      try {
        console.log(`Verificando habilidades automáticas para o nível ${novoNivel}`);
        const resultadoHabilidades = await fichaService.adicionarHabilidadesAutomaticamente(
          props.ficha.id, 
          nivelClasse.classe.id, 
          novoNivel
        );
        
        if (resultadoHabilidades.success) {
          console.log(`Verificação de habilidades concluída: ${resultadoHabilidades.message}`);
        } else {
          console.warn('Verificação de habilidades falhou:', resultadoHabilidades.message);
        }
      } catch (habError) {
        console.warn('Erro ao verificar habilidades automáticas:', habError);
      }
    
      // Atualiza o nível total da ficha baseado na soma dos níveis das classes
      try {
        await fichaService.atualizarNivelPelasSomas(props.ficha.id);
      } catch (nivelError) {
        console.warn('Não foi possível atualizar o nível pela soma das classes:', nivelError);
        // Continuamos mesmo se falhar
      }
      
      // Recarrega a ficha com diagnóstico aprimorado
      console.log('Recarregando ficha após subir nível da classe...');
      await fichaStore.carregarFicha(props.ficha.id);
      
      // Verifica se os dados da classe foram carregados corretamente
      const classesAposSubida = classesDoPersonagem.value;
      console.log('Classes após subir de nível:', classesAposSubida);
      console.log('Número de classes após subir nível:', classesAposSubida.length);
      
      // Verifica se a classe que subiu de nível está com o valor atualizado
      const classeAtualizada = classesAposSubida.find((c: any) => 
        c.classe?.id === nivelClasse.classe.id
      );
      console.log('Classe atualizada após subir nível:', classeAtualizada);
      
      // Notifica o componente pai que o nível foi atualizado
      const mensagemCompleta = `A classe ${nivelClasse.classe.nome} subiu para o nível ${nivelClasse.nivel + 1}!${mensagemHabilidades}`;
      emit('nivelAtualizado', {
        tipo: 'subirNivel',
        classe: nivelClasse.classe.nome,
        nivelNovo: nivelClasse.nivel + 1,
        mensagem: mensagemCompleta
      });
      
      console.log('Operação de subir nível concluída com sucesso');
      
      // Fechamos o modal após tudo ser processado com um pequeno delay
      // para garantir que a UI possa renderizar qualquer feedback antes
      setTimeout(() => {
        fecharModal();
      }, 800); // Aumentamos o delay para dar mais tempo para o processamento
    }
  } catch (error: any) {
    console.error('Erro completo ao subir de nível:', error);
    
    // Tratamento de erro aprimorado
    if (error.message) {
      erro.value = error.message;
    } else if (error.response?.data?.detail) {
      erro.value = error.response.data.detail;
    } else if (error.response?.data?.message) {
      erro.value = error.response.data.message;
    } else if (error.response?.status === 500) {
      erro.value = 'Erro interno no servidor ao processar a solicitação.';
    } else {
      erro.value = 'Ocorreu um erro ao subir de nível da classe.';
    }
  } finally {
    loading.value = false;
  }
}

async function adicionarNovaClasse() {
  if (!props.ficha) {
    erro.value = 'Ficha do personagem não encontrada';
    return;
  }
  
  if (!novaClasseId.value) {
    erro.value = 'Selecione uma classe para adicionar';
    return;
  }
  
  loading.value = true;
  erro.value = '';
  
  try {
    // Verificar se já possui essa classe
    const classeJaExiste = classesDoPersonagem.value.some((nivelClasse: any) => 
      nivelClasse.classe && nivelClasse.classe.id === novaClasseId.value
    );
    
    if (classeJaExiste) {
      erro.value = 'O personagem já possui esta classe. Use a opção de subir nível da classe existente.';
      loading.value = false;
      return;
    }
    
    console.log(`Adicionando nova classe (ID: ${novaClasseId.value}) ao personagem (ID: ${props.ficha.id})`);
    
    let sucessoAdicao = false;
    let response: any = null;
    try {
      // Tentamos adicionar a classe usando a API normal
      response = await fichaService.adicionarClasse(props.ficha.id, novaClasseId.value);
      console.log('Resposta da adição de classe:', response);
      sucessoAdicao = true;
    } catch (err: any) {
      // Se falhar com erro 500, tentamos uma abordagem alternativa
      if (err.response?.status === 500) {
        console.warn('Erro 500 ao adicionar classe, verificando possível problema de comunicação');
        
        // Aqui poderíamos implementar uma solução alternativa no futuro
        // como tentar outro endpoint ou usar um mock para desenvolvimento
        
        // Por enquanto, informamos ao usuário
        throw new Error('O servidor encontrou um erro ao processar a solicitação. Por favor, tente novamente mais tarde.');
      } else {
        // Se for outro erro, propagamos normalmente
        throw err;
      }
    }
    
    if (sucessoAdicao) {
      // As habilidades agora são adicionadas automaticamente pelo backend
      // Podemos verificar se houve habilidades adicionadas na resposta
      let mensagemHabilidades = '';
      if (response.data?.habilidades_adicionadas && response.data.habilidades_adicionadas.length > 0) {
        const nomeHabilidades = response.data.habilidades_adicionadas.map((h: any) => h.nome).join(', ');
        mensagemHabilidades = ` ${response.data.habilidades_adicionadas.length} habilidade(s) adicionada(s) automaticamente: ${nomeHabilidades}`;
      }
      
      // Verificação adicional via função de habilidades (apenas para log/debug)
      try {
        console.log(`Verificando habilidades automáticas para a nova classe (nível 1)`);
        const resultadoHabilidades = await fichaService.adicionarHabilidadesAutomaticamente(
          props.ficha.id, 
          novaClasseId.value, 
          1 // Nível 1 da nova classe
        );
        
        if (resultadoHabilidades.success) {
          console.log(`Verificação de habilidades concluída: ${resultadoHabilidades.message}`);
        } else {
          console.warn('Verificação de habilidades falhou:', resultadoHabilidades.message);
        }
      } catch (habError) {
        console.warn('Erro ao verificar habilidades automáticas:', habError);
      }
      
      // Atualiza o nível total da ficha baseado na soma dos níveis das classes
      try {
        await fichaService.atualizarNivelPelasSomas(props.ficha.id);
      } catch (nivelError) {
        console.warn('Não foi possível atualizar o nível pela soma das classes:', nivelError);
        // Continuamos mesmo se falhar
      }
      
      try {
        // Recarrega a ficha com diagnóstico melhorado
        console.log('Recarregando ficha após adicionar classe...');
        await fichaStore.carregarFicha(props.ficha.id);
        
        // Verifica se os dados das classes foram carregados corretamente
        const classesAposAdicao = classesDoPersonagem.value;
        console.log('Classes após adicionar nova classe:', classesAposAdicao);
        console.log('Número de classes após adição:', classesAposAdicao.length);
        
        // Verifica se a nova classe foi adicionada corretamente
        const novaClasseAdicionada = classesAposAdicao.find((c: any) => 
          c.classe?.id === novaClasseId.value
        );
        console.log('Nova classe adicionada encontrada nos dados:', novaClasseAdicionada);
        
      } catch (recarregarErro) {
        console.error('Erro ao recarregar a ficha:', recarregarErro);
        // Mesmo que falhe ao recarregar, consideramos a operação concluída
      }
      
      // Obtém o nome da classe adicionada
      const classeAdicionada = todasClasses.value.find(c => c.id === novaClasseId.value);
      const nomeClasse = classeAdicionada ? classeAdicionada.nome : 'Nova classe';
      
      // Notifica o componente pai que o nível foi atualizado
      const mensagemCompleta = `A classe ${nomeClasse} foi adicionada ao personagem!${mensagemHabilidades}`;
      emit('nivelAtualizado', {
        tipo: 'adicionarClasse',
        classe: nomeClasse,
        nivelNovo: 1,
        mensagem: mensagemCompleta
      });
      
      // Limpa a seleção
      novaClasseId.value = null;
      
      console.log('Operação de adicionar classe concluída com sucesso');
      
      // Fechamos o modal com um pequeno delay para garantir que a UI atualize corretamente
      setTimeout(() => {
        fecharModal();
      }, 800); // Aumentamos o delay para dar mais tempo para o processamento
    }
  } catch (error: any) {
    console.error('Erro completo ao adicionar classe:', error);
    
    // Tratamento de erro aprimorado
    if (error.message) {
      erro.value = error.message;
    } else if (error.response?.data?.detail) {
      erro.value = error.response.data.detail;
    } else if (error.response?.status === 500) {
      erro.value = 'Erro interno no servidor ao adicionar a classe. Por favor, tente novamente mais tarde.';
    } else {
      erro.value = 'Ocorreu um erro ao adicionar a classe.';
    }
    
    // Logar detalhes adicionais do erro
    if (error.response) {
      console.error(`Status HTTP: ${error.response.status}`);
      console.error('Dados da resposta:', error.response.data);
    }
  } finally {
    loading.value = false;
  }
}

// Gerenciamento da remoção de classe
function confirmarRemoverClasse(nivelClasse: NivelClasseFicha) {
  classeParaRemover.value = nivelClasse;
  mostrarDialogoRemocao.value = true;
}

function cancelarRemocao() {
  mostrarDialogoRemocao.value = false;
  classeParaRemover.value = null;
}

async function removerClasse() {
  if (!props.ficha || !classeParaRemover.value?.classe) {
    erro.value = 'Dados da classe incompletos';
    console.error('Erro ao remover classe: classe inválida', classeParaRemover.value);
    return;
  }
  
  removendoClasse.value = true;
  erro.value = '';
  
  try {
    console.log(`Removendo classe ${classeParaRemover.value.classe.nome} (ID: ${classeParaRemover.value.classe.id}) com ${classeParaRemover.value.nivel} níveis`);
    await fichaService.removerClasse(props.ficha.id, classeParaRemover.value.classe.id);
    
    // Atualiza o nível total da ficha baseado na soma dos níveis das classes
    try {
      await fichaService.atualizarNivelPelasSomas(props.ficha.id);
    } catch (nivelError) {
      console.warn('Não foi possível atualizar o nível pela soma das classes:', nivelError);
      // Continuamos mesmo se falhar
    }
    
    // Recarrega a ficha
    await fichaStore.carregarFicha(props.ficha.id);
    
    // Guarda o nome da classe removida para a mensagem
    const nomeClasseRemovida = classeParaRemover.value.classe.nome;
    
    // Notifica o componente pai que o nível foi atualizado
    emit('nivelAtualizado', {
      tipo: 'removerClasse',
      classe: nomeClasseRemovida,
      mensagem: `A classe ${nomeClasseRemovida} foi removida do personagem!`
    });
    
    // Fecha o diálogo
    mostrarDialogoRemocao.value = false;
    classeParaRemover.value = null;
    
    console.log('Operação de remover classe concluída com sucesso');
    
    // Fechamos o modal
    fecharModal();
  } catch (error: any) {
    console.error('Erro ao remover classe:', error);
    erro.value = error.response?.data?.detail || 'Ocorreu um erro ao remover a classe.';
  } finally {
    removendoClasse.value = false;
  }
}

function fecharModal() {
  console.log('Fechando modal...');
  
  // Reinicia os valores
  activeTab.value = 'subirNivel';
  novaClasseId.value = null;
  erro.value = '';
  mostrarDialogoRemocao.value = false;
  classeParaRemover.value = null;
  loading.value = false;
  
  // Emitimos o evento de fechamento diretamente
  emit('close');
  console.log('Evento close emitido');
  
  // Também podemos tentar forçar a atualização da UI
  nextTick(() => {
    console.log('UI atualizada após fechar modal');
  });
}

// Carregar todas as classes disponíveis para adicionar
onMounted(async () => {
  console.log('SubirNivelModal montado');
  
  // Carregamos dados somente se tivermos o ID da ficha
  if (props.ficha?.id) {
    try {
      // Verificar e corrigir o nível do personagem se necessário
      await fichaService.atualizarNivelPelasSomas(props.ficha.id);
      
      // Buscar apenas classes que o personagem ainda não possui
      const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id);
      todasClasses.value = classes;
    } catch (error) {
      console.error('Erro ao carregar classes disponíveis:', error);
    }
  }
});  // Recarregar classes quando o modal for aberto
watch(() => props.isOpen, async (novoValor) => {
  console.log('Modal isOpen mudou para:', novoValor);
  if (novoValor && props.ficha?.id) {
    try {
      // Resetamos o estado quando o modal é aberto
      erro.value = '';
      activeTab.value = 'subirNivel';
      novaClasseId.value = null;
      mostrarDialogoRemocao.value = false;
      classeParaRemover.value = null;
      
      // Verificar e corrigir o nível do personagem se necessário
      try {
        await fichaService.atualizarNivelPelasSomas(props.ficha.id);
      } catch (nivelError) {
        console.warn('Não foi possível atualizar o nível pela soma das classes:', nivelError);
        // Continuamos mesmo se falhar
      }
      
      // Carregamos as classes disponíveis
      const classes = await fichaService.buscarClassesDisponiveis(props.ficha.id);
      todasClasses.value = classes;
      verificarClassesPersonagem(); // Verifica estado das classes ao abrir modal
    } catch (error) {
      console.error('Erro ao carregar classes disponíveis:', error);
    }
  }
});

// Função para ajudar na depuração de problemas com classes
function verificarClassesPersonagem() {
  if (!props.ficha) {
    console.warn('Ficha não está disponível');
    return;
  }
  
  console.log('===== VERIFICAÇÃO DE CLASSES DO PERSONAGEM =====');
  console.log('Nível total na ficha:', props.ficha.nivel);
  console.log('Nível total calculado:', nivelTotalCalculado.value);
  
  // Verifica todas as propriedades possíveis onde os dados de classe podem estar
  const propsFicha = Object.keys(props.ficha);
  console.log('Propriedades disponíveis na ficha:', propsFicha.join(', '));
  
  // Verifica se niveisClasse existe (formato camelCase no modelo)
  if (props.ficha.niveisClasse && props.ficha.niveisClasse.length > 0) {
    console.log('📌 niveisClasse está definido com', props.ficha.niveisClasse.length, 'itens');
    let somaClasses = 0;
    props.ficha.niveisClasse.forEach((nc: any, idx: number) => {
      console.log(`  [${idx}] Classe: ${nc.classe?.nome || 'SEM NOME'}, Nível: ${nc.nivel || '?'}, ID: ${nc.classe?.id || '?'}`);
      somaClasses += nc.nivel || 0;
    });
    console.log('Soma dos níveis de todas as classes em niveisClasse:', somaClasses);
  } else {
    console.warn('⚠️ niveisClasse não existe ou está vazio');
  }
  
  // Verifica formato alternativo (formato snake_case da API)
  const niveisClassesAlt = (props.ficha as any)?.niveis_classes;
  if (niveisClassesAlt && niveisClassesAlt.length > 0) {
    console.log('📌 niveis_classes está definido com', niveisClassesAlt.length, 'itens');
    let somaClassesAlt = 0;
    niveisClassesAlt.forEach((nc: any, idx: number) => {
      console.log(`  [${idx}] Classe: ${nc.classe?.nome || 'SEM NOME'}, Nível: ${nc.nivel || '?'}, ID: ${nc.classe?.id || '?'}`);
      somaClassesAlt += nc.nivel || 0;
    });
    console.log('Soma dos níveis de todas as classes em niveis_classes:', somaClassesAlt);
  } else {
    console.warn('⚠️ niveis_classes não existe ou está vazio');
  }
  
  // Verifica formato do Django ORM
  const niveisClasseORM = (props.ficha as any)?.nivelclasseficha_set;
  if (niveisClasseORM && niveisClasseORM.length > 0) {
    console.log('📌 nivelclasseficha_set está definido com', niveisClasseORM.length, 'itens');
    let somaClassesORM = 0;
    niveisClasseORM.forEach((nc: any, idx: number) => {
      console.log(`  [${idx}] Classe: ${nc.classe?.nome || 'SEM NOME'}, Nível: ${nc.nivel || '?'}, ID: ${nc.classe?.id || '?'}`);
      somaClassesORM += nc.nivel || 0;
    });
    console.log('Soma dos níveis de todas as classes em nivelclasseficha_set:', somaClassesORM);
  } else {
    console.warn('⚠️ nivelclasseficha_set não existe ou está vazio');
  }
  
  // Verifica a computed property que estamos usando
  console.log('📌 Computed property classesDoPersonagem:', classesDoPersonagem.value);
  console.log('Comprimento da computed property:', classesDoPersonagem.value.length);
  
  console.log('===== FIM DA VERIFICAÇÃO =====');
}
</script>

<style scoped>
.tab-content {
  padding: 1rem 0;
}

.modal-content {
  width: 95%;
  max-width: 500px;
}
</style>
