import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from '../../../environments/environment';
import { Ficha } from '../models';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private apiUrl = environment.apiUrl;

  constructor(private http: HttpClient) { }

  getFichaById(id: number): Observable<Ficha> {
    const urlCompleta = `${this.apiUrl}/personagem/${id}/`;
    
    console.log('ApiService: A tentar fazer GET para:', urlCompleta);
    
    return this.http.get<any>(urlCompleta).pipe(
      map(dadosDaApi => new Ficha(dadosDaApi))
    );
  }
}