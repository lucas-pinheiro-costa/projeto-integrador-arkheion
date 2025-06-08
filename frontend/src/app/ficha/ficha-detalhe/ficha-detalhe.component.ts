import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common'; // Necessário para *ngIf, etc.
import { ApiService } from '../../core/services/api.service';
import { Ficha } from '../../core/models';

@Component({
  selector: 'app-ficha-detalhe',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './ficha-detalhe.component.html',
  //styleUrls: ['./ficha-detalhe.component.css']
})
export class FichaDetalheComponent implements OnInit {
  ficha?: Ficha;

  constructor(private apiService: ApiService) { }

  ngOnInit(): void {
    console.log('FichaDetalheComponent foi iniciado. A chamar a API...');

    this.apiService.getFichaById(6).subscribe({
      next: (dadosFicha) => {
        this.ficha = dadosFicha;
        console.log('Ficha carregada com sucesso!', this.ficha);
      },
      error: (err) => {
        console.error('Ocorreu um erro ao buscar a ficha:', err);
      }
    });
  }
}