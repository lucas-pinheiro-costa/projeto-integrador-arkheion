import type { Ficha } from '@/models'
import { fichaService } from '@/services/api.service'
import { defineStore } from 'pinia'
import { computed, ref } from 'vue'

export const useFichaStore = defineStore('ficha', () => {
    const ficha = ref<Ficha | null>(null)
    const activeTab = ref<'combate' | 'habilidades'>('combate')
    const loading = ref(false)
    const error = ref<string | null>(null)

    const classesDoPersonagem = computed(() => {
        if (!ficha.value) return []
        return (ficha.value as any)['niveis_classes'] || []
    })

    const resistencias = computed(() => {
        if (!ficha.value) return []
        const pericias = (ficha.value as any)['pericias_treinadas'] || []
        return pericias.filter((p: any) => ['for', 'ref', 'von'].includes(p.pericia?.nome))
    })

    const periciasTreinadas = computed(() => {
        if (!ficha.value) return []
        return (ficha.value as any)['pericias_treinadas'] || []    
    })

    const outrasPericias = computed(() => {
        if (!ficha.value) return []
        const pericias = (ficha.value as any)['pericias_treinadas'] || []
        return pericias.filter((p: any) => !['for', 'ref', 'von'].includes(p.pericia?.nome))
    })

    const vidaMaximaCalculada = computed(() => {
        if (!ficha.value) return 0
        const fichaData = ficha.value as any
        const atributos = fichaData['atributos_ficha'] || []
        const niveisClasses = fichaData['niveis_classes'] || []
        
        // Pega o valor de Constituição
        const atributoConst = atributos.find((af: any) => af.atributo?.nome === 'con')
        const constValor = atributoConst ? atributoConst.valor : 0
        
        if (!niveisClasses || niveisClasses.length === 0) { 
            return 10 + constValor 
        }
        
        // Primeira classe define a vida base
        const primeiraClasse = niveisClasses[0]?.classe
        if (!primeiraClasse) return 10 + constValor
        
        // Nível 1: Vida base da primeira classe + CON
        let vidaTotal = (primeiraClasse.vida_base || 0) + constValor
        
        // Para cada nível adicional de todas as classes: vida_por_nivel + CON
        niveisClasses.forEach((nivelClasse: any, index: number) => {
            if (nivelClasse.classe) {
                const vidaPorNivel = nivelClasse.classe.vida_por_nivel || 0
                const nivel = nivelClasse.nivel || 0
                
                if (index === 0) {
                    // Primeira classe: adiciona (vida_por_nivel + CON) × (nivel - 1)
                    // porque o nível 1 já foi contado com vida_base
                    vidaTotal += (vidaPorNivel + constValor) * Math.max(0, nivel - 1)
                } else {
                    // Outras classes: adiciona (vida_por_nivel + CON) × nivel
                    vidaTotal += (vidaPorNivel + constValor) * nivel
                }
            }
        })
        
        return vidaTotal
    })

    const manaMaximaCalculada = computed(() => {
        if (!ficha.value) return 0
        const fichaData = ficha.value as any
        const niveisClasses = fichaData['niveis_classes'] || []
        
        if (!niveisClasses || niveisClasses.length === 0) { 
            return 0 
        }
        
        return niveisClasses.reduce((total: number, nivelClasse: any) => {
            const manaPorNivel = nivelClasse.classe?.mana_por_nivel || 0
            const nivel = nivelClasse.nivel || 0
            return total + (manaPorNivel * nivel)
        }, 0)
    })

    async function carregarFicha(id: number) {
        loading.value = true
        error.value = null
        try {
            console.log(`Carregando ficha com ID: ${id}`)
            ficha.value = await fichaService.buscarPorId(id)
            console.log('Ficha carregada com sucesso!', ficha.value)
            
            // Após carregar a ficha, calcular os valores de todas as perícias
            if (ficha.value) {
                const pericias = (ficha.value as any)['pericias_treinadas'] || []
                pericias.forEach((pericia: any) => {
                    calcularValorPericia(pericia)
                })
                console.log('Valores das perícias recalculados após carregamento')
            }
        } catch (err: any) {
            const errorMessage = err.response?.data?.message || err.message || 'Erro desconhecido'
            error.value = `Erro ao carregar a ficha: ${errorMessage}`
            console.error('Erro detalhado:', {
                status: err.response?.status,
                statusText: err.response?.statusText,
                data: err.response?.data,
                message: err.message,
                url: err.config?.url
            })
        } finally {
            loading.value = false
        }
    }

    function selecionarAba(tab: 'combate' | 'habilidades') {
        activeTab.value = tab
    }

    function alterarValor(campo: 'vida_atual' | 'mana_atual', valor: number) {
        if (ficha.value) {
            ;(ficha.value as any)[campo] += valor
            // Salva os recursos automaticamente após alterar o valor
            salvarRecursos()
        }
    }

    async function atualizarTreinamento(pericia: any) {
        if (!ficha.value) return
        
        const estadoAnterior = pericia.treinado
        try {
            // Recalcula o valor imediatamente no frontend para feedback instantâneo
            calcularValorPericia(pericia)
            
            // Envia a atualização para o backend
            const response = await fichaService.atualizarPericiaTreino(ficha.value.id, pericia.id, pericia.treinado)
            console.log('Treinamento atualizado com sucesso!')
            
            // Se o backend retornar um valor calculado diferente, usamos ele
            if (response.data && response.data.valor_calculado !== undefined) {
                pericia.valor_calculado = response.data.valor_calculado
            }
        } catch (err) {
            console.error('Erro ao salvar treinamento:', err)
            // Reverte o estado em caso de erro
            pericia.treinado = estadoAnterior
            // Recalcula novamente com o estado revertido
            calcularValorPericia(pericia)
        }
    }

    function calcularValorPericia(pericia: any) {
        if (!ficha.value) return
        
        try {
            // Se a perícia requer treinamento e o personagem não está treinado, o valor é zero
            if (pericia.pericia?.requer_treino && !pericia.treinado) {
                pericia.valor_calculado = 0
                console.log(`Perícia ${pericia.pericia?.nome} requer treino e não está treinada. Valor = 0`)
                return 0
            }
            
            // Busca o nível do personagem
            const nivel = ficha.value.nivel || 0
            
            // Calcula o modificador de atributo usando atributo_chave (não atributo_relacionado)
            let valorAtributo = 0
            if (pericia.atributo_chave && pericia.atributo_chave.length > 0) {
                // Soma todos os valores dos atributos chave (geralmente será apenas 1)
                valorAtributo = pericia.atributo_chave.reduce((sum: number, attr: any) => {
                    return sum + (attr.valor || 0)
                }, 0)
            }
            
            // Bônus de metade do nível, arredondado para baixo
            const metadeNivel = Math.floor(nivel / 2)
            
            // Bônus de treinamento baseado no nível do personagem
            let bonusTreino = 0
            if (pericia.treinado) {
                if (nivel >= 0 && nivel <= 5) {
                    bonusTreino = 2
                } else if (nivel >= 6 && nivel <= 14) {
                    bonusTreino = 4
                } else if (nivel >= 15) {
                    bonusTreino = 6
                }
            }
    
            // Bônus adicional personalizado
            const bonusAdicional = parseInt(pericia.bonus_adicional) || 0
            
            // Cálculo final do valor da perícia
            const valor = metadeNivel + valorAtributo + bonusTreino + bonusAdicional
            
            // Forçar a atualização da propriedade para garantir reatividade
            pericia.valor_calculado = valor
    
            console.log(`Cálculo perícia ${pericia.pericia?.nome}: ${valor} = ${metadeNivel} (nível/2) + ${valorAtributo} (atributo) + ${bonusTreino} (treino) + ${bonusAdicional} (bônus)`)
            
            return valor
        } catch (err) {
            console.error('Erro ao calcular valor da perícia:', err)
            // Em caso de erro, retorna um valor padrão
            pericia.valor_calculado = 0
            return 0
        }
    }

    async function atualizarBonusAdicional(pericia: any) {
        if (!ficha.value) return
        
        const bonusAnterior = pericia.bonus_adicional
        
        try {
            // Recalcula o valor imediatamente no frontend para feedback instantâneo
            calcularValorPericia(pericia)
            
            // Envia a atualização para o backend
            const response = await fichaService.atualizarPericiaBonus(
                ficha.value.id, 
                pericia.pericia.id, 
                pericia.bonus_adicional
            )
            console.log('Bônus atualizado com sucesso!')
            
            // Se o backend retornar um valor calculado diferente, usamos ele
            if (response.data && response.data.valor_calculado !== undefined) {
                pericia.valor_calculado = response.data.valor_calculado
            }
        } catch (err) {
            console.error('Erro ao salvar bônus:', err)
            // Reverte o bônus em caso de erro
            pericia.bonus_adicional = bonusAnterior
            // Recalcula novamente com o bônus revertido
            calcularValorPericia(pericia)
        }
    }

    async function atualizarAtributoChave(pericia: any, atributoFichaId: number) {
        if (!ficha.value) return
        
        const atributoAnterior = pericia.atributo_chave ? [...pericia.atributo_chave] : []
        
        try {
            // Envia a atualização para o backend
            const response = await fichaService.atualizarPericiaAtributoChave(
                ficha.value.id,
                pericia.id,
                atributoFichaId
            )
            
            console.log('Atributo chave atualizado com sucesso!', response.data)
            
            // Atualiza com os dados retornados do backend (que incluem o valor_calculado atualizado)
            if (response.data?.data) {
                Object.assign(pericia, response.data.data)
            }
            
            // Se o backend retornou o valor_calculado diretamente, usa ele
            if (response.data?.valor_calculado !== undefined) {
                pericia.valor_calculado = response.data.valor_calculado
            }
            
            console.log('Valor atualizado:', pericia.valor_calculado)
        } catch (err) {
            console.error('Erro ao salvar atributo chave:', err)
            // Reverte o atributo em caso de erro
            pericia.atributo_chave = atributoAnterior
            calcularValorPericia(pericia)
        }
    }

    async function salvarRecursos() {
        if (!ficha.value) return
        
        const payload = {
            vida_atual: (ficha.value as any).vida_atual,
            mana_atual: (ficha.value as any).mana_atual
        }
        
        try {
            await fichaService.atualizarRecursos(ficha.value.id, payload)
            console.log("Recursos salvos no backend com sucesso!")
        } catch (err) {
            console.error("Erro ao salvar recursos:", err)
        }
    }

    // Função para recalcular todas as perícias de uma vez
    function recalcularTodasPericias() {
        if (!ficha.value) return
        
        try {
            console.log('Iniciando recálculo de todas as perícias...')
            const pericias = (ficha.value as any)['pericias_treinadas'] || []
            
            if (pericias.length === 0) {
                console.log('Nenhuma perícia encontrada para recalcular')
                return
            }
            
            pericias.forEach((pericia: any) => {
                calcularValorPericia(pericia)
            })
            
            console.log(`Recalculadas ${pericias.length} perícias com sucesso!`)
        } catch (err) {
            console.error('Erro ao recalcular todas as perícias:', err)
        }
    }

    // Funções para gerenciamento de nível
    async function subirUmNivel() {
        if (!ficha.value) return
        
        loading.value = true
        error.value = null
        
        try {
            await fichaService.subirNivel(ficha.value.id)
            // Recarrega a ficha para obter os novos valores
            await carregarFicha(ficha.value.id)
        } catch (err: any) {
            console.error('Erro ao subir de nível:', err)
            error.value = err.message || 'Erro ao subir de nível'
        } finally {
            loading.value = false
        }
    }

    async function setarNivel(nivel: number) {
        if (!ficha.value) return
        
        loading.value = true
        error.value = null
        
        try {
            await fichaService.setarNivel(ficha.value.id, nivel)
            // Recarrega a ficha para obter os novos valores
            await carregarFicha(ficha.value.id)
        } catch (err: any) {
            console.error('Erro ao definir nível:', err)
            error.value = err.message || 'Erro ao definir nível'
        } finally {
            loading.value = false
        }
    }

    return { 
        // Estado
        ficha, 
        activeTab, 
        loading, 
        error, 
        // Computed
        classesDoPersonagem, 
        resistencias, 
        periciasTreinadas,
        outrasPericias, 
        vidaMaximaCalculada, 
        manaMaximaCalculada, 
        // Actions
        carregarFicha, 
        selecionarAba, 
        alterarValor, 
        atualizarTreinamento, 
        atualizarBonusAdicional,
        atualizarAtributoChave, 
        salvarRecursos,
        calcularValorPericia,
        recalcularTodasPericias,
        // Funções de nível
        subirUmNivel,
        setarNivel
    }
})

