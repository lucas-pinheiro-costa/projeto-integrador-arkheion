// Modelo base para o User do Django (pode ser expandido conforme necessário)
export interface User {
  id: number;
  username: string;
  email?: string;
  first_name?: string;
  last_name?: string;
}

// --- Enums para as "choices" dos modelos Django ---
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

// --- Modelos Base (Classes) ---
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
  descricao: string = '';
  homebrew: boolean = false;
  constructor(data: Partial<Raca> = {}) { Object.assign(this, data); }
}

export class Origem {
  id: number = 0;
  nome: string = '';
  descricao: string = '';
  homebrew: boolean = false;
  constructor(data: Partial<Origem> = {}) { Object.assign(this, data); }
}

export class Divindade {
  id: number = 0;
  nome: string = '';
  descricao: string = '';
  simbolo: string = '';
  obrigacoes: string = '';
  restricoes: string = '';
  homebrew: boolean = false;
  constructor(data: Partial<Divindade> = {}) { Object.assign(this, data); }
}

export class Classe {
  id: number = 0;
  nome: string = '';
  descricao: string = '';
  proficiencia: string = '';
  vida_base: number = 0;
  vida_por_nivel: number = 0;
  mana_base: number = 0;
  mana_por_nivel: number = 0;
  pericias_treinadas: string = '';
  pericias_para_escolher: string = '';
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