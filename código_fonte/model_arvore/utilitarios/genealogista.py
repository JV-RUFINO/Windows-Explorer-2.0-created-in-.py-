
from os import sep


'=== CÓDIGO REAL ==='


class Genealogista_Vegetal: # Herda Reino Plantae
    def __init__( _ , nome: str):
        _.nome       = nome

    def __hash__( _ ) -> int:
        return hash( _ )

    @property
    def genealogia(_) -> str: # separando toda a arvore genealogica até o descendente mais novo
        return _.nome.split( sep )

    @genealogia.getter
    def apelido(_) -> str: # o nome que o arquivo tem quando vc procurar no Windows Explorer
        return _.genealogia[-1]
    
    @genealogia.getter
    def parentesco(_) -> list: # listagem de todos as pastas que procedem o arquivo até o penultimo
        return _.genealogia[:-1]


'=== TESTES ==='


if __name__ == "__main__":
    nome = '1\dos\ges\cses'

    A = Genealogista_Vegetal(nome)

    print(A)
    