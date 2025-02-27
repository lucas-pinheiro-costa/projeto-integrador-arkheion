# Diagrama de Classes de Projeto

```mermaid
classDiagram
    class Pericia {
        +nome: CharField
        +requer_treino: BooleanField
    }

    class Atributo {
        +nome: CharField
        +ordem: IntegerField
    }

    class PericiaTreinada {
        +treinado: BooleanField
        +bonus_adicional: IntegerField
        +verificarTreino()
        +calcularValor()
        +adicionarBonus(int)
    }

    class AtributoFicha {
        +valor: IntegerField
    }

    class Ataque {
        +nome: CharField
        +descricao: TextField
        +dano: CharField
        +tipo_dano: CharField
        +resistencia: CharField
    }

    class Classe {
        +nome: CharField
        +descricao: TextField
        +proficiencia: TextField
        +vida_base: IntegerField
        +vida_por_nivel: IntegerField
        +mana_base: IntegerField
        +mana_por_nivel: IntegerField
        +pericias_treinadas: TextField
        +pericias_para_escolher: TextField
    }

    class NivelClasseFicha {
        +nivel: IntegerField
    }

    class Origem {
        +nome: CharField
        +descricao: TextField
        +poderes_concedidos_origem: CharField
    }

    class Raca {
        +nome: CharField
        +descricao: TextField
        +poderes_concedidos_raca: CharField
    }

    class Habilidade {
        +nome: CharField
        +descricao: TextField
        +origem: CharField
        +ativo: BooleanField
        +nivel_habilidade: IntegerField
    }

    class Ficha {
        +dono: ForeignKey
        +nome: CharField
        +nivel: IntegerField
        +divindade: CharField
        +cd: CharField
        +ca: CharField
        +vida_atual: IntegerField
        +mana_atual: IntegerField
        +exp: IntegerField
        +deslocamento: CharField
        +tamanho: CharField
        +calcularVida()
        +calcularMana()
        +setarNivel(args)
        +subirUmNivel()
        +calcular_todas_pericias()
    }

    namespace django.contrib.auth{
        class User {
            <<Django Model>>
        }
    }

    User "1" *--> "*" Ficha
    PericiaTreinada "1" -- "0..*" AtributoFicha
    Atributo "1" -- "0..*" AtributoFicha
    Pericia "1" -- "0..*" PericiaTreinada 
    Ficha "1" -- "0..*" PericiaTreinada 
    Ficha "1" -- "0..*" AtributoFicha 
    Ficha "1" -- "0..*" Habilidade 
    Ficha "1" -- "0..*" Ataque 
    Ficha "1" -- "0..*" Raca 
    Ficha "1" -- "0..*" Origem 
    Classe "1" -- "0..*" NivelClasseFicha 
    Ficha "1" -- "0..*" NivelClasseFicha 
    Raca "1" -- "0..*" Habilidade 
    Origem "1" -- "0..*" Habilidade 
    Classe "1" -- "0..*" Habilidade 
```

## Glossário

|  Termo            |  Explicação                                        |
| ----------------- | -------------------------------------------------- |
| **Ficha**          | Representa o conjunto de informações de um personagem, como nome, nível, atributos, classe, origem, raça, ataques, perícias, etc.  |
| **Classe**         | Define a classe do personagem, determinando suas características como vida base, mana, e o quanto esses atributos aumentam com o nível. |
| **Origem**         | Representa a origem do personagem, como seu passado ou linhagem, que pode influenciar suas habilidades e poderes. |
| **Raça**           | Define a espécie ou grupo étnico do personagem, com características e habilidades próprias. |
| **Atributo**       | Características que determinam a força, agilidade, inteligência e outros aspectos do personagem. |
| **AtributoFicha**  | Relaciona os atributos ao personagem, armazenando o valor de cada atributo específico na ficha do personagem. |
| **Perícia**        | Habilidade ou competência específica que o personagem pode ter, como usar armas, alquimia, etc. |
| **PeríciaTreinada**| Indica se o personagem treinou ou não uma determinada perícia, afetando o valor de sua habilidade nessa área. |
| **Ataque**         | Define os ataques do personagem, incluindo seu nome, dano e tipo de dano. |
| **User**           | Representa o usuário no sistema, que pode criar e gerenciar as fichas dos personagens. |

