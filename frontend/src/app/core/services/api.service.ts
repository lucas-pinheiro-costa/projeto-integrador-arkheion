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

    console.log('ApiService: A tentar fazer GET via proxy para:', urlRelativa);

    return this.http.get<any>(urlRelativa).pipe(
      map(dadosDaApi => new Ficha(dadosDaApi))
    );
  }
}