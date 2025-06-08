import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../core/services/api.service';
import { Ficha } from '../../core/models';

@Component({
  selector: 'app-ficha-detalhe',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './ficha-detalhe.component.html',
  styleUrls: ['./ficha-detalhe.component.css']
})
export class FichaDetalheComponent implements OnInit {
  ficha?: Ficha;
  activeTab: 'combate' | 'habilidades' = 'combate';
  private debounceTimers: { [key: string]: any } = {}; // Objeto para múltiplos timers

  constructor(private apiService: ApiService) { }

  ngOnInit(): void {
    this.apiService.getFichaById(5).subscribe({
      next: (dadosFicha) => {
        this.ficha = dadosFicha;
        console.log('Ficha carregada com sucesso!', this.ficha);
      },
      error: (err) => {
        console.error('Ocorreu um erro ao buscar a ficha:', err);
      }
    });
  }

  // --- GETTERS ---
  get classesDoPersonagem(): any[] {
    if (!this.ficha) return [];
    return (this.ficha as any)['niveis_classes'] || [];
  }

  get resistencias(): any[] {
    if (!this.ficha) return [];
    const pericias = (this.ficha as any)['pericias_treinadas'] || [];
    return pericias.filter((p: any) => ['for', 'ref', 'von'].includes(p.pericia?.nome));
  }

  get outrasPericias(): any[] {
    if (!this.ficha) return [];
    const pericias = (this.ficha as any)['pericias_treinadas'] || [];
    return pericias.filter((p: any) => !['for', 'ref', 'von'].includes(p.pericia?.nome));
  }

  get vidaMaximaCalculada(): number {
    if (!this.ficha) return 0;
    const fichaData = this.ficha as any;
    const atributos = fichaData['atributos_ficha'] || [];
    const niveisClasses = fichaData['niveis_classes'] || [];
    const atributoConst = atributos.find((af: any) => af.atributo?.nome === 'con');
    const constValor = atributoConst ? atributoConst.valor : 0;
    if (!niveisClasses || niveisClasses.length === 0) { return 10 + constValor; }
    const primeiraClasse = niveisClasses[0]?.classe;
    if (!primeiraClasse) return 10 + constValor;
    let vidaTotal = (primeiraClasse.vida_base || 0) + constValor;
    niveisClasses.forEach((nivelClasse: any) => {
        if(nivelClasse.classe) {
            vidaTotal += (nivelClasse.classe.vida_por_nivel || 0) * (nivelClasse.nivel || 0);
        }
    });
    vidaTotal -= primeiraClasse.vida_por_nivel || 0;
    return vidaTotal;
  }

  get manaMaximoCalculado(): number {
    if (!this.ficha) return 0;
    const fichaData = this.ficha as any;
    const niveisClasses = fichaData['niveis_classes'] || [];
    if (!niveisClasses || niveisClasses.length === 0) { return 0; }
    return niveisClasses.reduce((total: number, nivelClasse: any) => {
        const manaPorNivel = nivelClasse.classe?.mana_por_nivel || 0;
        const nivel = nivelClasse.nivel || 0;
        return total + (manaPorNivel * nivel);
    }, 0);
  }

  // --- Funções de Interação ---

  selecionarAba(tab: 'combate' | 'habilidades'): void {
    this.activeTab = tab;
  }

  alterarValor(campo: 'vida_atual' | 'mana_atual', valor: number): void {
    if (this.ficha) {
      (this.ficha as any)[campo] += valor;
      this.onRecursoChange();
    }
  }

  onRecursoChange(): void {
    clearTimeout(this.debounceTimers['recursos']);
    this.debounceTimers['recursos'] = setTimeout(() => {
      this.salvarRecursosAtuais();
    }, 1000); // Espera 1 segundo após a última alteração para salvar
  }

  salvarRecursosAtuais(): void {
    if (!this.ficha) return;
    const payload = {
      vida_atual: (this.ficha as any).vida_atual,
      mana_atual: (this.ficha as any).mana_atual
    };
    this.apiService.atualizarRecursos(this.ficha.id, payload).subscribe({
      next: () => console.log("Recursos salvos no backend com sucesso!"),
      error: err => console.error("Erro ao salvar recursos:", err)
    });
  }
  
  atualizarTreinamento(pericia: any): void {
    if (!this.ficha) return;
    const novoEstado = pericia.treinado;
    this.apiService.atualizarPericiaTreino(this.ficha.id, pericia.id, novoEstado).subscribe({
      next: (response) => {
        const pericias = (this.ficha as any)['pericias_treinadas'];
        const index = pericias.findIndex((p: any) => p.id === pericia.id);
        if (index !== -1) {
          pericias[index] = response.data;
        }
      },
      error: (err) => {
        console.error('Erro ao salvar no backend:', err);
        pericia.treinado = !novoEstado; 
      }
    });
  }

  /**
   * NOVO MÉTODO: Atualiza o bónus adicional de uma perícia com debounce.
   */
  atualizarBonusAdicional(pericia: any): void {
    if (!this.ficha) return;

    // Chave única para o timer de cada perícia
    const timerKey = `bonus_${pericia.id}`;
    clearTimeout(this.debounceTimers[timerKey]);

    this.debounceTimers[timerKey] = setTimeout(() => {
      // CORREÇÃO: Adicionada verificação de nulidade dentro do callback.
      if (!this.ficha) {
        return;
      }
      
      // O valor já foi atualizado pelo [(ngModel)]
      const novoBonus = pericia.bonus_adicional;
      console.log(`Atualizando bônus da perícia '${pericia.pericia?.nome}' para: ${novoBonus}`);

      this.apiService.atualizarPericiaBonus(this.ficha.id, pericia.pericia.id, novoBonus).subscribe({
        next: (response) => {
          console.log('Bônus salvo no backend!', response);
          // Atualiza a perícia com os dados retornados pelo backend para manter tudo sincronizado
          const pericias = (this.ficha as any)['pericias_treinadas'];
          const index = pericias.findIndex((p: any) => p.id === pericia.id);
          if (index !== -1) {
            pericias[index] = response.data;
          }
        },
        error: (err) => console.error('Erro ao salvar bônus:', err)
      });
    }, 1000); // Espera 1 segundo para salvar
  }
}
