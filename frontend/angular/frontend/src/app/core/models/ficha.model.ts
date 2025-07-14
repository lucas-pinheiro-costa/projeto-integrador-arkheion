// Modelo base para o User do Django (pode ser expandido conforme necessário)
export interface User {
  id: number;
  username: string;
  email?: string;
}

// Enums para as "choices" dos modelos Django
export enum PericiaNome {
  Acrobacia = 'acr', Adestramento = 'ade', Atletismo = 'atl', Atuacao = 'atu',
  Cavalgar = 'cav', Conhecimento = 'con', Cura = 'cur', Diplomacia = 'dip',
  Enganacao = 'eng', Fortitude = 'for', Furtividade = 'fur', Guerra = 'gue',
  Iniciativa = 'ini', Intimidacao = 'int', Intuicao = 'inu', Investigacao = 'inv',
  Jogatina = 'jog', Ladinagem = 'lad', Luta = 'lut', Misticismo = 'mis',
  Nobreza = 'nob', Oficio = 'ofi', Percepcao = 'per', Pilotagem = 'pil',
  Pontaria = 'pon', Reflexos = 'ref', Religiao = 'rel', Sobrevivencia = 'sob',
  Vontade = 'von',
}

export enum AtributoNome {
  Forca = 'for', Destreza = 'des', Constituicao = 'con',
  Inteligencia = 'int', Sabedoria = 'sab', Carisma = 'car',
}

export enum TipoDano {
  Impacto = 'imp', Perfuracao = 'per', Corte = 'cor', Mental = 'men',
  Acido = 'acd', Eletricidade = 'ele', Essencia = 'esc', Fogo = 'fog',
  Frio = 'fri', Luz = 'luz', Trevas = 'tre', Veneno = 'ven',
}

export enum OrigemHabilidade {
  Raca = 'rc', Origem = 'or', Classe = 'cl', Geral = 'ge',
  Destino = 'de', Tormenta = 'to', Outro = 'ou',
}

// --- Modelos Base ---
export class Pericia {
  id: number = 0;
  nome: PericiaNome = PericiaNome.Acrobacia;
  requer_treino: boolean = false;
  constructor(data: Partial<Pericia> = {}) { Object.assign(this, data); }
}

export class Atributo {
  id: number = 0;
  nome: AtributoNome = AtributoNome.Forca;
  ordem: number = 0;
  constructor(data: Partial<Atributo> = {}) { Object.assign(this, data); }
}

export class Raca {
  id: number = 0;
  nome: string = '';
  descricao?: string;
  homebrew: boolean = false;
  constructor(data: Partial<Raca> = {}) { Object.assign(this, data); }
}

export class Origem {
  id: number = 0;
  nome: string = '';
  descricao?: string;
  homebrew: boolean = false;
  constructor(data: Partial<Origem> = {}) { Object.assign(this, data); }
}

export class Divindade {
    id: number = 0;
    nome: string = '';
    descricao?: string;
    simbolo?: string;
    obrigacoes?: string;
    restricoes?: string;
    homebrew: boolean = false;
    constructor(data: Partial<Divindade> = {}) { Object.assign(this, data); }
}

export class Classe {
  id: number = 0;
  nome: string = '';
  descricao?: string;
  proficiencia: string = '';
  vida_base: number = 0;
  vida_por_nivel: number = 0;
  mana_base: number = 0;
  mana_por_nivel: number = 0;
  pericias_treinadas?: string;
  pericias_para_escolher?: string;
  homebrew: boolean = false;
  constructor(data: Partial<Classe> = {}) { Object.assign(this, data); }
}

export class Habilidade {
  id: number = 0;
  nome: string = '';
  descricao: string = '';
  origem: OrigemHabilidade = OrigemHabilidade.Geral;
  ativo: boolean = false;
  nivel_habilidade: number = 0;
  raca_pers?: Raca;
  origem_pers?: Origem;
  classe_pers?: Classe;
  divindade_pers?: Divindade;
  homebrew: boolean = false;
  constructor(data: Partial<Habilidade> = {}) { Object.assign(this, data); }
}

export class Ataque {
  id: number = 0;
  nome: string = '';
  descricao: string = '';
  dano: string = '';
  tipo_dano: TipoDano = TipoDano.Impacto;
  pericia?: Pericia;
  resistencia: string = '---';
  homebrew: boolean = false;
  constructor(data: Partial<Ataque> = {}) { Object.assign(this, data); }
}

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
  verificarTreino(): number { /* ...lógica... */ return 0; }
  calcularValor(): number { /* ...lógica... */ return 0; }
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