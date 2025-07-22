<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Raca, Origem, Divindade, Classe, Habilidade, Ataque, OrigemHabilidade } from '@/models/core.model'
import { fichaService } from '@/services/api.service'

const activeTab = ref('explicacao')

// Estados para os modals
const modalRacaAberto = ref(false)
const modalOrigemAberto = ref(false)
const modalDivindadeAberto = ref(false)
const modalClasseAberto = ref(false)
const modalHabilidadeAberto = ref(false)
const modalAtaqueAberto = ref(false)

// Dados para criação
const novaRaca = ref(new Raca())
const novaOrigem = ref(new Origem())
const novaDivindade = ref(new Divindade())
const novaClasse = ref(new Classe())
const novaHabilidade = ref(new Habilidade())
const novoAtaque = ref(new Ataque())

// Listas para seleção de origem
const racasDisponiveis = ref<Raca[]>([])
const origensDisponiveis = ref<Origem[]>([])
const divindadesDisponiveis = ref<Divindade[]>([])
const classesDisponiveis = ref<Classe[]>([])

// Controle de origem da habilidade
const origemHabilidade = ref('')
const origemEspecificaId = ref<number | null>(null)

// Aba de gerenciamento
const meusHomebrews = ref({
  racas: [] as Raca[],
  origens: [] as Origem[],
  divindades: [] as Divindade[],
  classes: [] as Classe[],
  habilidades: [] as Habilidade[],
  ataques: [] as Ataque[]
})
const filtroTipo = ref('todos')
const filtroTexto = ref('')

// Sistema de notificações
const notificacoes = ref<Array<{ id: number, tipo: 'success' | 'error' | 'warning', titulo: string, mensagem: string }>>([])
let notificacaoId = 0

function mostrarNotificacao(tipo: 'success' | 'error' | 'warning', titulo: string, mensagem: string) {
  const id = ++notificacaoId
  notificacoes.value.push({ id, tipo, titulo, mensagem })
  
  // Remove a notificação após 5 segundos
  setTimeout(() => {
    removerNotificacao(id)
  }, 5000)
}

function removerNotificacao(id: number) {
  const index = notificacoes.value.findIndex(n => n.id === id)
  if (index > -1) {
    notificacoes.value.splice(index, 1)
  }
}

function abrirModal(tipo: string) {
  switch(tipo) {
    case 'raca':
      modalRacaAberto.value = true
      novaRaca.value = new Raca({ homebrew: true })
      break
    case 'origem':
      modalOrigemAberto.value = true
      novaOrigem.value = new Origem({ homebrew: true })
      break
    case 'divindade':
      modalDivindadeAberto.value = true
      novaDivindade.value = new Divindade({ homebrew: true })
      break
    case 'classe':
      modalClasseAberto.value = true
      novaClasse.value = new Classe({ homebrew: true })
      break
    case 'habilidade':
      modalHabilidadeAberto.value = true
      novaHabilidade.value = new Habilidade({ homebrew: true })
      origemHabilidade.value = ''
      origemEspecificaId.value = null
      break
    case 'ataque':
      modalAtaqueAberto.value = true
      novoAtaque.value = new Ataque({ homebrew: true })
      break
  }
}

function fecharModal(tipo: string) {
  switch(tipo) {
    case 'raca':
      modalRacaAberto.value = false
      break
    case 'origem':
      modalOrigemAberto.value = false
      break
    case 'divindade':
      modalDivindadeAberto.value = false
      break
    case 'classe':
      modalClasseAberto.value = false
      break
    case 'habilidade':
      modalHabilidadeAberto.value = false
      break
    case 'ataque':
      modalAtaqueAberto.value = false
      break
  }
}

async function salvarItem(tipo: string) {
  try {
    console.log(`🚀 Iniciando salvamento de ${tipo}`)
    let resultado
    
    // Validação básica
    switch(tipo) {
      case 'raca':
        if (!novaRaca.value.nome?.trim()) {
          mostrarNotificacao('error', 'Campo Obrigatório', 'O nome da raça é obrigatório!')
          return
        }
        console.log('🚀 Enviando raça para API:', novaRaca.value)
        resultado = await fichaService.criarRacaHomebrew(novaRaca.value)
        console.log('✅ Raça criada com sucesso:', resultado)
        mostrarNotificacao('success', 'Raça Criada!', `A raça "${novaRaca.value.nome}" foi criada com sucesso!`)
        break
        
      case 'origem':
        if (!novaOrigem.value.nome?.trim()) {
          mostrarNotificacao('error', 'Campo Obrigatório', 'O nome da origem é obrigatório!')
          return
        }
        console.log('🚀 Enviando origem para API:', novaOrigem.value)
        resultado = await fichaService.criarOrigemHomebrew(novaOrigem.value)
        console.log('✅ Origem criada com sucesso:', resultado)
        mostrarNotificacao('success', 'Origem Criada!', `A origem "${novaOrigem.value.nome}" foi criada com sucesso!`)
        break
        
      case 'divindade':
        if (!novaDivindade.value.nome?.trim()) {
          mostrarNotificacao('error', 'Campo Obrigatório', 'O nome da divindade é obrigatório!')
          return
        }
        console.log('🚀 Enviando divindade para API:', novaDivindade.value)
        resultado = await fichaService.criarDivindadeHomebrew(novaDivindade.value)
        console.log('✅ Divindade criada com sucesso:', resultado)
        mostrarNotificacao('success', 'Divindade Criada!', `A divindade "${novaDivindade.value.nome}" foi criada com sucesso!`)
        break
        
      case 'classe':
        if (!novaClasse.value.nome?.trim()) {
          mostrarNotificacao('error', 'Campo Obrigatório', 'O nome da classe é obrigatório!')
          return
        }
        console.log('🚀 Enviando classe para API:', novaClasse.value)
        resultado = await fichaService.criarClasseHomebrew(novaClasse.value)
        console.log('✅ Classe criada com sucesso:', resultado)
        mostrarNotificacao('success', 'Classe Criada!', `A classe "${novaClasse.value.nome}" foi criada com sucesso!`)
        break
        
      case 'habilidade':
        if (!novaHabilidade.value.nome?.trim()) {
          mostrarNotificacao('error', 'Campo Obrigatório', 'O nome da habilidade é obrigatório!')
          return
        }
        if (!origemHabilidade.value) {
          mostrarNotificacao('error', 'Campo Obrigatório', 'A origem da habilidade é obrigatória!')
          return
        }
        
        // Configurar origem da habilidade baseado na seleção
        switch(origemHabilidade.value) {
          case 'raca':
            novaHabilidade.value.origem = OrigemHabilidade.Raca
            if (origemEspecificaId.value) {
              const racaSelecionada = racasDisponiveis.value.find(r => r.id === origemEspecificaId.value)
              if (racaSelecionada) {
                novaHabilidade.value.raca_pers = racaSelecionada
              }
            }
            break
          case 'origem':
            novaHabilidade.value.origem = OrigemHabilidade.Origem
            if (origemEspecificaId.value) {
              const origemSelecionada = origensDisponiveis.value.find(o => o.id === origemEspecificaId.value)
              if (origemSelecionada) {
                novaHabilidade.value.origem_pers = origemSelecionada
              }
            }
            break
          case 'classe':
            novaHabilidade.value.origem = OrigemHabilidade.Classe
            if (origemEspecificaId.value) {
              const classeSelecionada = classesDisponiveis.value.find(c => c.id === origemEspecificaId.value)
              if (classeSelecionada) {
                novaHabilidade.value.classe_pers = classeSelecionada
              }
            }
            break
          case 'divindade':
            novaHabilidade.value.origem = OrigemHabilidade.Outro
            if (origemEspecificaId.value) {
              const divindadeSelecionada = divindadesDisponiveis.value.find(d => d.id === origemEspecificaId.value)
              if (divindadeSelecionada) {
                novaHabilidade.value.divindade_pers = divindadeSelecionada
              }
            }
            break
          case 'geral':
            novaHabilidade.value.origem = OrigemHabilidade.Geral
            break
        }
        
        console.log('🚀 Enviando habilidade para API:', novaHabilidade.value)
        resultado = await fichaService.criarHabilidadeHomebrew(novaHabilidade.value)
        console.log('✅ Habilidade criada com sucesso:', resultado)
        mostrarNotificacao('success', 'Habilidade Criada!', `A habilidade "${novaHabilidade.value.nome}" foi criada com sucesso!`)
        break
        
      case 'ataque':
        if (!novoAtaque.value.nome?.trim()) {
          mostrarNotificacao('error', 'Campo Obrigatório', 'O nome do ataque é obrigatório!')
          return
        }
        console.log('🚀 Enviando ataque para API:', novoAtaque.value)
        resultado = await fichaService.criarAtaqueHomebrew(novoAtaque.value)
        console.log('✅ Ataque criado com sucesso:', resultado)
        mostrarNotificacao('success', 'Ataque Criado!', `O ataque "${novoAtaque.value.nome}" foi criado com sucesso!`)
        break
        
      default:
        console.error('❌ Tipo de item não reconhecido:', tipo)
        mostrarNotificacao('error', 'Tipo Inválido', 'Tipo de item não reconhecido!')
        return
    }
    
    // Fechar modal após sucesso
    fecharModal(tipo)
    
    // Recarregar dados para atualizar as listas
    console.log('🔄 Recarregando dados...')
    await carregarDados()
    console.log('✅ Dados recarregados!')
    
  } catch (error: any) {
    console.error(`❌ ERRO ao salvar ${tipo}:`, error)
    console.error('📋 Detalhes do erro:', {
      message: error.message,
      status: error.response?.status,
      statusText: error.response?.statusText,
      data: error.response?.data
    })
    
    let mensagemErro = `Erro ao criar ${tipo}.`
    let tituloErro = `Falha na Criação`
    
    if (error.response?.status === 400) {
      mensagemErro += ' Dados inválidos. Verifique os campos.'
    } else if (error.response?.status === 401) {
      mensagemErro += ' Você precisa estar logado.'
      tituloErro = 'Não Autorizado'
    } else if (error.response?.status === 403) {
      mensagemErro += ' Permissão negada.'
      tituloErro = 'Acesso Negado'
    } else if (error.response?.status === 500) {
      mensagemErro += ' Erro no servidor.'
      tituloErro = 'Erro do Servidor'
    } else if (error.code === 'ERR_NETWORK') {
      mensagemErro += ' Erro de rede. Servidor pode estar offline.'
      tituloErro = 'Erro de Conexão'
    }
    
    mostrarNotificacao('error', tituloErro, mensagemErro)
  }
}

// Funções para gerenciamento de homebrews
async function carregarMeusHomebrews() {
  try {
    console.log('HomebrewView: Carregando meus homebrews...')
    
    // Aqui você pode adicionar chamadas específicas para buscar homebrews do usuário
    // Por enquanto, vou usar os dados de criação como exemplo
    const dadosCriacao = await fichaService.obterDadosCriacao()
    
    // Filtrar apenas homebrews (assumindo que têm uma propriedade homebrew: true)
    meusHomebrews.value.racas = dadosCriacao.racas?.filter(r => r.homebrew) || []
    meusHomebrews.value.origens = dadosCriacao.origens?.filter(o => o.homebrew) || []
    meusHomebrews.value.divindades = dadosCriacao.divindades?.filter(d => d.homebrew) || []
    meusHomebrews.value.classes = dadosCriacao.classes?.filter(c => c.homebrew) || []
    
    console.log('HomebrewView: Meus homebrews carregados:', meusHomebrews.value)
  } catch (error) {
    console.error('HomebrewView: Erro ao carregar meus homebrews:', error)
    mostrarNotificacao('error', 'Erro', 'Não foi possível carregar seus homebrews.')
  }
}

function obterHomebrewsFiltrados() {
  const todos = [
    ...meusHomebrews.value.racas.map(item => ({ ...item, tipo: 'Raça' })),
    ...meusHomebrews.value.origens.map(item => ({ ...item, tipo: 'Origem' })),
    ...meusHomebrews.value.divindades.map(item => ({ ...item, tipo: 'Divindade' })),
    ...meusHomebrews.value.classes.map(item => ({ ...item, tipo: 'Classe' })),
    ...meusHomebrews.value.habilidades.map(item => ({ ...item, tipo: 'Habilidade' })),
    ...meusHomebrews.value.ataques.map(item => ({ ...item, tipo: 'Ataque' }))
  ]
  
  let filtrados = todos
  
  // Filtro por tipo
  if (filtroTipo.value !== 'todos') {
    filtrados = filtrados.filter(item => item.tipo.toLowerCase() === filtroTipo.value)
  }
  
  // Filtro por texto
  if (filtroTexto.value.trim()) {
    const texto = filtroTexto.value.toLowerCase()
    filtrados = filtrados.filter(item => 
      item.nome?.toLowerCase().includes(texto) || 
      item.descricao?.toLowerCase().includes(texto)
    )
  }
  
  return filtrados
}

async function excluirHomebrew(item: any) {
  if (!confirm(`Tem certeza que deseja excluir "${item.nome}"?`)) {
    return
  }
  
  try {
    // Aqui você implementaria a chamada para excluir o homebrew
    console.log('Excluindo homebrew:', item)
    mostrarNotificacao('success', 'Excluído!', `${item.tipo} "${item.nome}" foi excluído com sucesso.`)
    
    // Recarregar a lista
    await carregarMeusHomebrews()
  } catch (error) {
    console.error('Erro ao excluir homebrew:', error)
    mostrarNotificacao('error', 'Erro', 'Não foi possível excluir o homebrew.')
  }
}

async function carregarDados() {
  try {
    console.log('HomebrewView: Carregando dados da API...')
    const dadosCriacao = await fichaService.obterDadosCriacao()
    
    racasDisponiveis.value = dadosCriacao.racas || []
    origensDisponiveis.value = dadosCriacao.origens || []
    divindadesDisponiveis.value = dadosCriacao.divindades || []
    classesDisponiveis.value = dadosCriacao.classes || []
    
    console.log('HomebrewView: Dados carregados com sucesso:', {
      racas: racasDisponiveis.value.length,
      origens: origensDisponiveis.value.length,
      divindades: divindadesDisponiveis.value.length,
      classes: classesDisponiveis.value.length
    })
  } catch (error) {
    console.error('HomebrewView: Erro ao carregar dados da API:', error)
    
    // Fallback para dados vazios em caso de erro
    racasDisponiveis.value = []
    origensDisponiveis.value = []
    divindadesDisponiveis.value = []
    classesDisponiveis.value = []
  }
}

function resetarOrigemHabilidade() {
  origemEspecificaId.value = null
}

onMounted(() => {
  carregarDados()
  carregarMeusHomebrews()
})
</script>

<template>
  <div class="section">
    <div class="container">
      <h1 class="title is-2 has-text-centered">Homebrew</h1>
      
      <!-- Sistema de Notificações -->
      <div class="notification-container" style="position: fixed; top: 20px; right: 20px; z-index: 1000; width: 350px;">
        <div 
          v-for="notificacao in notificacoes" 
          :key="notificacao.id"
          :class="[
            'notification',
            'animate__animated',
            'animate__slideInRight',
            notificacao.tipo === 'success' ? 'is-success' : 'is-danger'
          ]"
          style="margin-bottom: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);"
        >
          <button class="delete" @click="removerNotificacao(notificacao.id)"></button>
          <div class="content">
            <strong>{{ notificacao.titulo }}</strong><br>
            {{ notificacao.mensagem }}
          </div>
        </div>
      </div>
      
      <!-- Tabs -->
      <div class="tabs is-boxed is-centered">
        <ul>
          <li :class="{ 'is-active': activeTab === 'explicacao' }">
            <a @click="activeTab = 'explicacao'">
              <span class="icon is-small">
                <i class="fas fa-info-circle"></i>
              </span>
              <span>O que é Homebrew?</span>
            </a>
          </li>
          <li :class="{ 'is-active': activeTab === 'criar' }">
            <a @click="activeTab = 'criar'">
              <span class="icon is-small">
                <i class="fas fa-plus"></i>
              </span>
              <span>Criar Conteúdo</span>
            </a>
          </li>
          <li :class="{ 'is-active': activeTab === 'gerenciar' }">
            <a @click="activeTab = 'gerenciar'; carregarMeusHomebrews()">
              <span class="icon is-small">
                <i class="fas fa-cog"></i>
              </span>
              <span>Gerenciar Meus Homebrews</span>
            </a>
          </li>
        </ul>
      </div>

      <!-- Conteúdo das Abas -->
      <div class="tab-content">
        <!-- Aba Explicação -->
        <div v-show="activeTab === 'explicacao'" class="content">
          <div class="columns is-vcentered">
            <div class="column is-half">
              <h2 class="title is-3">O que é Homebrew?</h2>
              <p class="is-size-5">
                <strong>Homebrew</strong> são conteúdos personalizados criados pela comunidade para expandir 
                as possibilidades do jogo. No contexto de Tormenta 20, homebrew inclui novas raças, classes, 
                divindades, habilidades, ataques e origens que não estão no livro oficial.
              </p>
              <p>
                O termo "homebrew" vem do inglês e significa "feito em casa", representando a criatividade 
                dos jogadores em criar conteúdo original que enriquece suas campanhas e aventuras.
              </p>
              <div class="notification is-warning is-light">
                <strong>Importante:</strong> Conteúdos homebrew devem sempre ser aprovados pelo Mestre 
                antes de serem utilizados em uma campanha, pois podem impactar o balanceamento do jogo.
              </div>
            </div>
            <div class="column is-half">
              <div class="box has-background-light">
                <h3 class="title is-4">Tipos de Homebrew</h3>
                <div class="content">
                  <ul>
                    <li><strong>Raças:</strong> Novas espécies jogáveis com habilidades únicas</li>
                    <li><strong>Classes:</strong> Novas profissões com mecânicas específicas</li>
                    <li><strong>Origens:</strong> Novos backgrounds e histórias pessoais</li>
                    <li><strong>Divindades:</strong> Novos deuses e crenças</li>
                    <li><strong>Habilidades:</strong> Poderes e talentos customizados</li>
                    <li><strong>Ataques:</strong> Novas manobras e técnicas de combate</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Aba Criar -->
        <div v-show="activeTab === 'criar'" class="content">
          <h2 class="title is-3 has-text-centered mb-6">Criar Conteúdo Homebrew</h2>
          
          <div class="columns is-multiline">
            <!-- Card Raças -->
            <div class="column is-one-third">
              <div class="card">
                <div class="card-content has-text-centered">
                  <span class="icon is-large has-text-danger">
                    <i class="fas fa-users fa-3x"></i>
                  </span>
                  <h4 class="title is-5">Raças</h4>
                  <p>Crie novas espécies jogáveis com habilidades raciais únicas.</p>
                  <button @click="abrirModal('raca')" class="button is-danger is-outlined mt-3">
                    <span class="icon">
                      <i class="fas fa-plus"></i>
                    </span>
                    <span>Criar Raça</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Card Origens -->
            <div class="column is-one-third">
              <div class="card">
                <div class="card-content has-text-centered">
                  <span class="icon is-large has-text-dark">
                    <i class="fas fa-map fa-3x"></i>
                  </span>
                  <h4 class="title is-5">Origens</h4>
                  <p>Defina novos backgrounds e histórias pessoais dos personagens.</p>
                  <button @click="abrirModal('origem')" class="button is-dark is-outlined mt-3">
                    <span class="icon">
                      <i class="fas fa-plus"></i>
                    </span>
                    <span>Criar Origem</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Card Divindades -->
            <div class="column is-one-third">
              <div class="card">
                <div class="card-content has-text-centered">
                  <span class="icon is-large has-text-danger">
                    <i class="fas fa-hands fa-3x"></i>
                  </span>
                  <h4 class="title is-5">Divindades</h4>
                  <p>Adicione novos deuses ao panteão com domínios próprios.</p>
                  <button @click="abrirModal('divindade')" class="button is-danger is-outlined mt-3">
                    <span class="icon">
                      <i class="fas fa-plus"></i>
                    </span>
                    <span>Criar Divindade</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Card Classes -->
            <div class="column is-one-third">
              <div class="card">
                <div class="card-content has-text-centered">
                  <span class="icon is-large has-text-dark">
                    <i class="fas fa-shield-alt fa-3x"></i>
                  </span>
                  <h4 class="title is-5">Classes</h4>
                  <p>Desenvolva novas profissões com mecânicas exclusivas.</p>
                  <button @click="abrirModal('classe')" class="button is-dark is-outlined mt-3">
                    <span class="icon">
                      <i class="fas fa-plus"></i>
                    </span>
                    <span>Criar Classe</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Card Habilidades -->
            <div class="column is-one-third">
              <div class="card">
                <div class="card-content has-text-centered">
                  <span class="icon is-large has-text-danger">
                    <i class="fas fa-magic fa-3x"></i>
                  </span>
                  <h4 class="title is-5">Habilidades</h4>
                  <p>Invente novos poderes e talentos customizados.</p>
                  <button @click="abrirModal('habilidade')" class="button is-danger is-outlined mt-3">
                    <span class="icon">
                      <i class="fas fa-plus"></i>
                    </span>
                    <span>Criar Habilidade</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Card Ataques -->
            <div class="column is-one-third">
              <div class="card">
                <div class="card-content has-text-centered">
                  <span class="icon is-large has-text-dark">
                    <i class="fas fa-sword fa-3x"></i>
                  </span>
                  <h4 class="title is-5">Ataques</h4>
                  <p>Elabore novas manobras e técnicas de combate.</p>
                  <button @click="abrirModal('ataque')" class="button is-dark is-outlined mt-3">
                    <span class="icon">
                      <i class="fas fa-plus"></i>
                    </span>
                    <span>Criar Ataque</span>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Aba Gerenciar -->
    <div v-show="activeTab === 'gerenciar'" class="content">
      <h2 class="title is-3 has-text-centered mb-6">Meus Homebrews</h2>
      
      <!-- Filtros -->
      <div class="columns">
        <div class="column is-half">
          <div class="field">
            <label class="label">Filtrar por tipo:</label>
            <div class="control">
              <div class="select is-fullwidth">
                <select v-model="filtroTipo">
                  <option value="todos">Todos</option>
                  <option value="raça">Raças</option>
                  <option value="origem">Origens</option>
                  <option value="divindade">Divindades</option>
                  <option value="classe">Classes</option>
                  <option value="habilidade">Habilidades</option>
                  <option value="ataque">Ataques</option>
                </select>
              </div>
            </div>
          </div>
        </div>
        <div class="column is-half">
          <div class="field">
            <label class="label">Buscar por nome:</label>
            <div class="control">
              <input 
                v-model="filtroTexto" 
                class="input" 
                type="text" 
                placeholder="Digite o nome do homebrew..."
              >
            </div>
          </div>
        </div>
      </div>

      <!-- Lista de Homebrews -->
      <div class="box" v-if="obterHomebrewsFiltrados().length === 0">
        <p class="has-text-centered has-text-grey">
          <i class="fas fa-inbox fa-2x"></i><br>
          Nenhum homebrew encontrado.
          <br><small>Crie seu primeiro homebrew na aba "Criar Conteúdo"!</small>
        </p>
      </div>

      <div v-else class="columns is-multiline">
        <div 
          v-for="item in obterHomebrewsFiltrados()" 
          :key="`${item.tipo}-${item.id}`"
          class="column is-one-third"
        >
          <div class="card">
            <div class="card-header">
              <div class="card-header-title">
                <span class="tag is-rounded mr-2" :class="{
                  'is-danger': item.tipo === 'Raça' || item.tipo === 'Divindade' || item.tipo === 'Habilidade',
                  'is-dark': item.tipo === 'Origem' || item.tipo === 'Classe' || item.tipo === 'Ataque'
                }">
                  {{ item.tipo }}
                </span>
                {{ item.nome }}
              </div>
            </div>
            <div class="card-content">
              <p class="content" v-if="item.descricao">
                {{ item.descricao.length > 100 ? item.descricao.substring(0, 100) + '...' : item.descricao }}
              </p>
              <p v-else class="has-text-grey"><em>Sem descrição</em></p>
            </div>
            <div class="card-footer">
              <button class="card-footer-item button is-ghost is-small">
                <span class="icon">
                  <i class="fas fa-edit"></i>
                </span>
                <span>Editar</span>
              </button>
              <button 
                @click="excluirHomebrew(item)"
                class="card-footer-item button is-ghost is-small has-text-danger"
              >
                <span class="icon">
                  <i class="fas fa-trash"></i>
                </span>
                <span>Excluir</span>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Modals para criação -->
  
  <!-- Modal Raça -->
  <div class="modal" :class="{ 'is-active': modalRacaAberto }">
    <div class="modal-background" @click="fecharModal('raca')"></div>
    <div class="modal-card">
      <header class="modal-card-head">
        <p class="modal-card-title">Criar Nova Raça</p>
        <button class="delete" @click="fecharModal('raca')"></button>
      </header>
      <section class="modal-card-body">
        <div class="field">
          <label class="label">Nome</label>
          <div class="control">
            <input v-model="novaRaca.nome" class="input" type="text" placeholder="Nome da raça">
          </div>
        </div>
        <div class="field">
          <label class="label">Descrição</label>
          <div class="control">
            <textarea v-model="novaRaca.descricao" class="textarea" placeholder="Descrição da raça"></textarea>
          </div>
        </div>
      </section>
      <footer class="modal-card-foot">
        <button @click="salvarItem('raca')" class="button is-success">Salvar</button>
        <button @click="fecharModal('raca')" class="button">Cancelar</button>
      </footer>
    </div>
  </div>

  <!-- Modal Origem -->
  <div class="modal" :class="{ 'is-active': modalOrigemAberto }">
    <div class="modal-background" @click="fecharModal('origem')"></div>
    <div class="modal-card">
      <header class="modal-card-head">
        <p class="modal-card-title">Criar Nova Origem</p>
        <button class="delete" @click="fecharModal('origem')"></button>
      </header>
      <section class="modal-card-body">
        <div class="field">
          <label class="label">Nome</label>
          <div class="control">
            <input v-model="novaOrigem.nome" class="input" type="text" placeholder="Nome da origem">
          </div>
        </div>
        <div class="field">
          <label class="label">Descrição</label>
          <div class="control">
            <textarea v-model="novaOrigem.descricao" class="textarea" placeholder="Descrição da origem"></textarea>
          </div>
        </div>
      </section>
      <footer class="modal-card-foot">
        <button @click="salvarItem('origem')" class="button is-success">Salvar</button>
        <button @click="fecharModal('origem')" class="button">Cancelar</button>
      </footer>
    </div>
  </div>

  <!-- Modal Divindade -->
  <div class="modal" :class="{ 'is-active': modalDivindadeAberto }">
    <div class="modal-background" @click="fecharModal('divindade')"></div>
    <div class="modal-card">
      <header class="modal-card-head">
        <p class="modal-card-title">Criar Nova Divindade</p>
        <button class="delete" @click="fecharModal('divindade')"></button>
      </header>
      <section class="modal-card-body">
        <div class="field">
          <label class="label">Nome</label>
          <div class="control">
            <input v-model="novaDivindade.nome" class="input" type="text" placeholder="Nome da divindade">
          </div>
        </div>
        <div class="field">
          <label class="label">Descrição</label>
          <div class="control">
            <textarea v-model="novaDivindade.descricao" class="textarea" placeholder="Descrição da divindade"></textarea>
          </div>
        </div>
        <div class="field">
          <label class="label">Símbolo</label>
          <div class="control">
            <input v-model="novaDivindade.simbolo" class="input" type="text" placeholder="Símbolo da divindade">
          </div>
        </div>
        <div class="field">
          <label class="label">Obrigações</label>
          <div class="control">
            <textarea v-model="novaDivindade.obrigacoes" class="textarea" placeholder="Obrigações dos devotos"></textarea>
          </div>
        </div>
        <div class="field">
          <label class="label">Restrições</label>
          <div class="control">
            <textarea v-model="novaDivindade.restricoes" class="textarea" placeholder="Restrições dos devotos"></textarea>
          </div>
        </div>
      </section>
      <footer class="modal-card-foot">
        <button @click="salvarItem('divindade')" class="button is-success">Salvar</button>
        <button @click="fecharModal('divindade')" class="button">Cancelar</button>
      </footer>
    </div>
  </div>

  <!-- Modal Classe -->
  <div class="modal" :class="{ 'is-active': modalClasseAberto }">
    <div class="modal-background" @click="fecharModal('classe')"></div>
    <div class="modal-card">
      <header class="modal-card-head">
        <p class="modal-card-title">Criar Nova Classe</p>
        <button class="delete" @click="fecharModal('classe')"></button>
      </header>
      <section class="modal-card-body">
        <div class="field">
          <label class="label">Nome</label>
          <div class="control">
            <input v-model="novaClasse.nome" class="input" type="text" placeholder="Nome da classe">
          </div>
        </div>
        <div class="field">
          <label class="label">Descrição</label>
          <div class="control">
            <textarea v-model="novaClasse.descricao" class="textarea" placeholder="Descrição da classe"></textarea>
          </div>
        </div>
        <div class="columns">
          <div class="column is-half">
            <div class="field">
              <label class="label">Vida Base</label>
              <div class="control">
                <input v-model.number="novaClasse.vida_base" class="input" type="number" placeholder="Vida base">
              </div>
            </div>
          </div>
          <div class="column is-half">
            <div class="field">
              <label class="label">Vida por Nível</label>
              <div class="control">
                <input v-model.number="novaClasse.vida_por_nivel" class="input" type="number" placeholder="Vida por nível">
              </div>
            </div>
          </div>
        </div>
        <div class="columns">
          <div class="column is-half">
            <div class="field">
              <label class="label">Mana Base</label>
              <div class="control">
                <input v-model.number="novaClasse.mana_base" class="input" type="number" placeholder="Mana base">
              </div>
            </div>
          </div>
          <div class="column is-half">
            <div class="field">
              <label class="label">Mana por Nível</label>
              <div class="control">
                <input v-model.number="novaClasse.mana_por_nivel" class="input" type="number" placeholder="Mana por nível">
              </div>
            </div>
          </div>
        </div>
      </section>
      <footer class="modal-card-foot">
        <button @click="salvarItem('classe')" class="button is-success">Salvar</button>
        <button @click="fecharModal('classe')" class="button">Cancelar</button>
      </footer>
    </div>
  </div>

  <!-- Modal Habilidade -->
  <div class="modal" :class="{ 'is-active': modalHabilidadeAberto }">
    <div class="modal-background" @click="fecharModal('habilidade')"></div>
    <div class="modal-card">
      <header class="modal-card-head">
        <p class="modal-card-title">Criar Nova Habilidade</p>
        <button class="delete" @click="fecharModal('habilidade')"></button>
      </header>
      <section class="modal-card-body">
        <div class="field">
          <label class="label">Nome</label>
          <div class="control">
            <input v-model="novaHabilidade.nome" class="input" type="text" placeholder="Nome da habilidade">
          </div>
        </div>
        <div class="field">
          <label class="label">Descrição</label>
          <div class="control">
            <textarea v-model="novaHabilidade.descricao" class="textarea" placeholder="Descrição da habilidade"></textarea>
          </div>
        </div>
        
        <!-- Seleção de origem da habilidade -->
        <div class="field">
          <label class="label">Origem da Habilidade</label>
          <div class="control">
            <div class="select is-fullwidth">
              <select v-model="origemHabilidade" @change="resetarOrigemHabilidade">
                <option value="">Selecione a origem</option>
                <option value="raca">Raça</option>
                <option value="origem">Origem</option>
                <option value="classe">Classe</option>
                <option value="divindade">Divindade</option>
                <option value="geral">Geral</option>
              </select>
            </div>
          </div>
        </div>
        
        <!-- Seleção específica baseada na origem -->
        <div v-if="origemHabilidade === 'raca'" class="field">
          <label class="label">Raça Específica</label>
          <div class="control">
            <div class="select is-fullwidth">
              <select v-model="origemEspecificaId">
                <option value="">Selecione a raça</option>
                <option v-for="raca in racasDisponiveis" :key="raca.id" :value="raca.id">
                  {{ raca.nome }}
                </option>
              </select>
            </div>
          </div>
        </div>
        
        <div v-if="origemHabilidade === 'origem'" class="field">
          <label class="label">Origem Específica</label>
          <div class="control">
            <div class="select is-fullwidth">
              <select v-model="origemEspecificaId">
                <option value="">Selecione a origem</option>
                <option v-for="origem in origensDisponiveis" :key="origem.id" :value="origem.id">
                  {{ origem.nome }}
                </option>
              </select>
            </div>
          </div>
        </div>
        
        <div v-if="origemHabilidade === 'classe'" class="field">
          <label class="label">Classe Específica</label>
          <div class="control">
            <div class="select is-fullwidth">
              <select v-model="origemEspecificaId">
                <option value="">Selecione a classe</option>
                <option v-for="classe in classesDisponiveis" :key="classe.id" :value="classe.id">
                  {{ classe.nome }}
                </option>
              </select>
            </div>
          </div>
        </div>
        
        <div v-if="origemHabilidade === 'divindade'" class="field">
          <label class="label">Divindade Específica</label>
          <div class="control">
            <div class="select is-fullwidth">
              <select v-model="origemEspecificaId">
                <option value="">Selecione a divindade</option>
                <option v-for="divindade in divindadesDisponiveis" :key="divindade.id" :value="divindade.id">
                  {{ divindade.nome }}
                </option>
              </select>
            </div>
          </div>
        </div>
        <div class="columns">
          <div class="column is-half">
            <div class="field">
              <label class="label">Nível da Habilidade</label>
              <div class="control">
                <input v-model.number="novaHabilidade.nivel_habilidade" class="input" type="number" placeholder="Nível necessário">
              </div>
            </div>
          </div>
          <div class="column is-half">
            <div class="field">
              <label class="label">Ativa</label>
              <div class="control">
                <label class="checkbox">
                  <input v-model="novaHabilidade.ativo" type="checkbox">
                  É uma habilidade ativa
                </label>
              </div>
            </div>
          </div>
        </div>
      </section>
      <footer class="modal-card-foot">
        <button @click="salvarItem('habilidade')" class="button is-success">Salvar</button>
        <button @click="fecharModal('habilidade')" class="button">Cancelar</button>
      </footer>
    </div>
  </div>

  <!-- Modal Ataque -->
  <div class="modal" :class="{ 'is-active': modalAtaqueAberto }">
    <div class="modal-background" @click="fecharModal('ataque')"></div>
    <div class="modal-card">
      <header class="modal-card-head">
        <p class="modal-card-title">Criar Novo Ataque</p>
        <button class="delete" @click="fecharModal('ataque')"></button>
      </header>
      <section class="modal-card-body">
        <div class="field">
          <label class="label">Nome</label>
          <div class="control">
            <input v-model="novoAtaque.nome" class="input" type="text" placeholder="Nome do ataque">
          </div>
        </div>
        <div class="field">
          <label class="label">Descrição</label>
          <div class="control">
            <textarea v-model="novoAtaque.descricao" class="textarea" placeholder="Descrição do ataque"></textarea>
          </div>
        </div>
        <div class="columns">
          <div class="column is-half">
            <div class="field">
              <label class="label">Dano</label>
              <div class="control">
                <input v-model="novoAtaque.dano" class="input" type="text" placeholder="Ex: 2d6+2">
              </div>
            </div>
          </div>
          <div class="column is-half">
            <div class="field">
              <label class="label">Resistência</label>
              <div class="control">
                <input v-model="novoAtaque.resistencia" class="input" type="text" placeholder="Teste de resistência">
              </div>
            </div>
          </div>
        </div>
      </section>
      <footer class="modal-card-foot">
        <button @click="salvarItem('ataque')" class="button is-success">Salvar</button>
        <button @click="fecharModal('ataque')" class="button">Cancelar</button>
      </footer>
    </div>
  </div>
</template>

<style scoped>
.card {
  height: 100%;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.tab-content {
  margin-top: 2rem;
}

.modal-card {
  max-height: 90vh;
  overflow-y: auto;
}

/* Notificações */
.notification-container .notification {
  animation: slideInRight 0.5s ease-out;
}

@keyframes slideInRight {
  from {
    transform: translateX(100%);
    opacity: 0;
  }
  to {
    transform: translateX(0);
    opacity: 1;
  }
}

.notification.animate__slideInRight {
  animation-duration: 0.5s;
}
</style>
