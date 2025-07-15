import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import type { Ficha } from '@/models'
import { fichaService } from '@/services/api.service'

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
        
        const atributoConst = atributos.find((af: any) => af.atributo?.nome === 'con')
        const constValor = atributoConst ? atributoConst.valor : 0
        
        if (!niveisClasses || niveisClasses.length === 0) { 
            return 10 + constValor 
        }
        
        const primeiraClasse = niveisClasses[0]?.classe
        if (!primeiraClasse) return 10 + constValor
        
        let vidaTotal = (primeiraClasse.vida_base || 0) + constValor
        niveisClasses.forEach((nivelClasse: any) => {
            if(nivelClasse.classe) {
                vidaTotal += (nivelClasse.classe.vida_por_nivel || 0) * (nivelClasse.nivel || 0)
            }
        })
        vidaTotal -= primeiraClasse.vida_por_nivel || 0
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
            const response = await fichaService.atualizarPericiaTreino(ficha.value.id, pericia.id, pericia.treinado)
            console.log('Treinamento atualizado com sucesso!')
            
            // Atualiza o valor calculado na própria perícia imediatamente
            if (response.data && response.data.valor_calculado !== undefined) {
                pericia.valor_calculado = response.data.valor_calculado
            } else {
                // Se não tiver valor calculado na resposta, vamos recalcular localmente
                calcularValorPericia(pericia)
            }
        } catch (err) {
            console.error('Erro ao salvar treinamento:', err)
            // Reverte o estado em caso de erro
            pericia.treinado = estadoAnterior
        }
    }

    // Função para calcular o valor da perícia localmente
    function calcularValorPericia(pericia: any) {
        if (!ficha.value) return
        
        const atributos = (ficha.value as any)['atributos_ficha'] || []
        const atributoRelacionado = atributos.find((af: any) => 
            af.atributo?.nome === pericia.pericia?.atributo_relacionado
        )
        
        let valor = 0
        // Adiciona o valor do atributo relacionado
        if (atributoRelacionado) {
            valor += atributoRelacionado.valor
        }
        
        // Adiciona o bônus por treinamento
        if (pericia.treinado) {
            valor += 2
        }
        
        // Adiciona o bônus adicional 
        valor += pericia.bonus_adicional || 0
        
        // Atualiza o valor calculado
        pericia.valor_calculado = valor
        
        return valor
    }

    async function atualizarBonusAdicional(pericia: any) {
        if (!ficha.value) return
        
        try {
            const response = await fichaService.atualizarPericiaBonus(
                ficha.value.id, 
                pericia.pericia.id, 
                pericia.bonus_adicional
            )
            console.log('Bônus atualizado com sucesso!')
            
            // Atualiza o valor calculado na própria perícia imediatamente
            if (response.data && response.data.valor_calculado !== undefined) {
                pericia.valor_calculado = response.data.valor_calculado
            } else {
                // Se não tiver valor calculado na resposta, vamos recalcular localmente
                calcularValorPericia(pericia)
            }
        } catch (err) {
            console.error('Erro ao salvar bônus:', err)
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
        salvarRecursos,
        calcularValorPericia
    }
})

