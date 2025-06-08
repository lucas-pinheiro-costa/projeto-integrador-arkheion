import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { FichaDetalheComponent } from './ficha/ficha-detalhe/ficha-detalhe.component';


@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, FichaDetalheComponent],
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss'
})
export class AppComponent {
  title = 'frontend';
}
