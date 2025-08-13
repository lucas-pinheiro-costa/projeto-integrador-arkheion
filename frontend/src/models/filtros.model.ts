// Interface para os filtros de busca avançada de fichas
export interface FiltrosBuscaAvancada {
  nome?: string;
  nivel_min?: number;
  nivel_max?: number;
  classe?: number[];
  raca?: number[];
  origem?: number[];
  divindade?: number;
}
