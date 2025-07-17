import type { User } from './core.model';
import { Atributo, Habilidade, Ataque, Pericia } from './core.model';

// --- Modelos de Relação (Through Models) do Monstro ---
export class AtributoMonstro {
    id: number = 0;
    atributo?: Atributo;
    monstro?: Monstro;
    valor: number = 0;
    constructor(data: Partial<AtributoMonstro> = {}) { Object.assign(this, data); }
}

export class MonstroPericia {
    id: number = 0;
    monstro?: Monstro;
    pericia?: Pericia;
    atributo_chave: AtributoMonstro[] = [];
    constructor(data: Partial<MonstroPericia> = {}) {
      Object.assign(this, data);
      if (data.atributo_chave) this.atributo_chave = data.atributo_chave.map(a => new AtributoMonstro(a));
    }
}

// --- Modelo Central do Monstro ---
export class Monstro {
    id: number = 0;
    dono?: User;
    nome: string = '';
    nivel: number = 0;
    nd: number = 0;
    cd?: string;
    ca?: string;
    vida: number = 0;
    mana: number = 0;
    deslocamento: string = '9 metros/ 6 quadrados';
    tamanho: string = 'Médio';
    atributosMonstro: AtributoMonstro[] = [];
    habilidades: Habilidade[] = [];
    ataques: Ataque[] = [];
    periciasMonstro: MonstroPericia[] = [];

    constructor(data: Partial<Monstro> = {}) {
        Object.assign(this, data);
        if (data.atributosMonstro) this.atributosMonstro = data.atributosMonstro.map(am => new AtributoMonstro(am));
        if (data.habilidades) this.habilidades = data.habilidades.map(h => new Habilidade(h));
        if (data.ataques) this.ataques = data.ataques.map(a => new Ataque(a));
        if (data.periciasMonstro) this.periciasMonstro = data.periciasMonstro.map(pm => new MonstroPericia(pm));
    }
}