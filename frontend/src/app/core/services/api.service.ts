import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { Ficha } from '../models';

@Injectable({
  providedIn: 'root'
})
export class ApiService {

  constructor(private http: HttpClient) { }

  getFichaById(id: number): Observable<Ficha> {
    const urlRelativa = `/arkheion_api/personagem/${id}/`;
    return this.http.get<any>(urlRelativa).pipe(
      map(dadosDaApi => new Ficha(dadosDaApi))
    );
  }

  atualizarPericiaTreino(fichaId: number, periciaId: number, treinado: boolean): Observable<any> {
    const url = `/arkheion_api/personagem/${fichaId}/update-pericia-treino/`;
    const payload = {
      pericia_id: periciaId,
      treinado: treinado
    };
    return this.http.post(url, payload);
  }

  atualizarRecursos(fichaId: number, recursos: { vida_atual?: number, mana_atual?: number }): Observable<any> {
    const url = `/arkheion_api/personagem/${fichaId}/update-resources/`;
    return this.http.post(url, recursos);
  }

  /**
   * NOVO MÉTODO: Atualiza o bónus adicional de uma perícia.
   * @param fichaId O ID da ficha principal.
   * @param periciaBaseId O ID do modelo base da Pericia (não PericiaTreinada).
   * @param bonus O novo valor do bónus.
   */
  atualizarPericiaBonus(fichaId: number, periciaBaseId: number, bonus: number): Observable<any> {
    const url = `/arkheion_api/personagem/${fichaId}/update-pericia-bonus/`;
    const payload = {
      pericia_id: periciaBaseId,
      bonus_adicional: bonus
    };
    console.log(`ApiService: Enviando POST para ${url} com dados:`, payload);
    return this.http.post(url, payload);
  }
}
