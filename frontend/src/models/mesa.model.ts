import type { User } from './core.model';
import { Ficha } from './ficha.model';
import { Monstro } from './monstro.model';

export enum TipoParticipanteMesa {
    Jogador = 'J',
    Mestre = 'M',
    Observador = 'O'
}

export class Mesa {
    id: number = 0;
    dono?: User;
    participantes: MesaParticipante[] = [];
    nome: string = '';
    descricao: string = '';
    data_criacao: string = '';

    constructor(data: Partial<Mesa> = {}) {
        Object.assign(this, data);
        if (data.participantes) this.participantes = data.participantes.map(p => new MesaParticipante(p));
    }
}

export class MesaParticipante {
    id: number = 0;
    mesa?: Mesa;
    jogador?: User;
    tipo: TipoParticipanteMesa = TipoParticipanteMesa.Jogador;
    data_entrada: string = '';
    data_saida?: string;
    iniciativa: number = 0;
    ficha?: Ficha;

    constructor(data: Partial<MesaParticipante> = {}) {
        Object.assign(this, data);
        if (data.ficha) this.ficha = new Ficha(data.ficha);
    }
}

export class MesaCombate {
    id: number = 0;
    mesa?: Mesa;
    turno_atual: number = 0;
    monstros: Monstro[] = [];

    constructor(data: Partial<MesaCombate> = {}) {
        Object.assign(this, data);
        if (data.monstros) this.monstros = data.monstros.map(m => new Monstro(m));
        if (data.mesa) this.mesa = new Mesa(data.mesa);
    }
}