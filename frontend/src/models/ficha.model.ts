import type { User } from './core.model';
import { Atributo, Pericia, Raca, Origem, Divindade, Classe, Habilidade, Ataque, AtributoNome, PericiaNome } from './core.model';

// --- Modelos de Relação (Through Models) da Ficha ---
export class AtributoFicha {
  id: number = 0;
  atributo?: Atributo;
  ficha?: Ficha;
  valor: number = 0;
  constructor(data: Partial<AtributoFicha> = {}) { Object.assign(this, data); }
}

export class NivelClasseFicha {
  id: number = 0;
  classe?: Classe;
  ficha?: Ficha;
  nivel: number = 1;
  constructor(data: Partial<NivelClasseFicha> = {}) { Object.assign(this, data); }
}

export class PericiaTreinada {
  id: number = 0;
  ficha?: Ficha;
  pericia?: Pericia;
  atributo_chave: AtributoFicha[] = [];
  treinado: boolean = false;
  bonus_adicional: number = 0;
  
  constructor(data: Partial<PericiaTreinada> = {}) {
    Object.assign(this, data);
    if (data.atributo_chave) this.atributo_chave = data.atributo_chave.map(a => new AtributoFicha(a));
  }

  verificarTreino(): number {
    if (this.treinado) {
      return this.pericia?.requer_treino ? 5 : 2;
    }
    return this.pericia?.requer_treino ? 0 : 0;
  }

  calcularValor(): number {
    const bonusAtributo = this.atributo_chave.reduce((total, atrib) => {
      const modificador = Math.floor((atrib.valor - 10) / 2);
      return total + modificador;
    }, 0);
    
    return bonusAtributo + this.verificarTreino() + this.bonus_adicional;
  }
}

// --- Modelo Central da Ficha ---
export class Ficha {
  id: number = 0;
  dono?: User;
  nome: string = '';
  nivel: number = 1;
  cd: string = '10';
  ca: string = '10';
  vida_atual: number = 0;
  mana_atual: number = 0;
  exp: number = 0;
  deslocamento: string = '9 metros/ 6 quadrados';
  tamanho: string = 'Médio';
  atributosFicha: AtributoFicha[] = [];
  habilidades: Habilidade[] = [];
  racas: Raca[] = [];
  origens: Origem[] = [];
  niveisClasse: NivelClasseFicha[] = [];
  ataques: Ataque[] = [];
  periciasTreinadas: PericiaTreinada[] = [];
  divindade?: Divindade;

  constructor(data: Partial<Ficha> = {}) {
    Object.assign(this, data);
    if (data.atributosFicha) this.atributosFicha = data.atributosFicha.map(a => new AtributoFicha(a));
    if (data.habilidades) this.habilidades = data.habilidades.map(h => new Habilidade(h));
    if (data.racas) this.racas = data.racas.map(r => new Raca(r));
    if (data.origens) this.origens = data.origens.map(o => new Origem(o));
    if (data.niveisClasse) this.niveisClasse = data.niveisClasse.map(nc => new NivelClasseFicha(nc));
    if (data.ataques) this.ataques = data.ataques.map(a => new Ataque(a));
    if (data.periciasTreinadas) this.periciasTreinadas = data.periciasTreinadas.map(p => new PericiaTreinada(p));
    if (data.divindade) this.divindade = new Divindade(data.divindade);
  }

  get vidaMaxima(): number {
    const atributoConst = this.atributosFicha.find(af => af.atributo?.nome === AtributoNome.Constituicao);
    const constValor = atributoConst ? atributoConst.valor : 0;
    if (!this.niveisClasse || this.niveisClasse.length === 0) return 10;
    const primeiraClasse = this.niveisClasse[0]?.classe;
    if (!primeiraClasse) return 10;
    let vidaTotal = (primeiraClasse.vida_base || 0) + constValor;
    this.niveisClasse.forEach(nivelClasse => {
        if(nivelClasse.classe) {
            vidaTotal += (nivelClasse.classe.vida_por_nivel || 0) * (nivelClasse.nivel || 0);
        }
    });
    vidaTotal -= primeiraClasse.vida_por_nivel || 0;
    return vidaTotal;
  }

  get manaMaximo(): number {
    if (!this.niveisClasse || this.niveisClasse.length === 0) return 0;
    return this.niveisClasse.reduce((total, nivelClasse) => {
        const manaPorNivel = nivelClasse.classe?.mana_por_nivel || 0;
        const nivel = nivelClasse.nivel || 0;
        return total + (manaPorNivel * nivel);
    }, 0);
  }
}