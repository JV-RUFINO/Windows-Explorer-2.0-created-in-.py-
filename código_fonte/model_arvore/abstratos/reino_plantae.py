from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# IMPORTAÇÕES GERAIS
from abc import ABC as Classe_Base_Abstrata, abstractmethod 

# PASTAS PRIMAS
from codigo_exterior import Etiquetas

'=== CÓDIGO REAL ==='

class Reino_Plantae(Classe_Base_Abstrata):
    '''
    CLASSE BASE ABSTRATA(ABC)
    -
    Função: Marca todas as estruturas que seguem o 'modelo_arvore'.
        Esse 'modelo_arvore' é uma relação de paralelo entre o sistema de arquivos do Windows Explorer e uma arvore
    '''

    def __init__( _ , nome : str) -> None:
        ...

    @staticmethod
    def TIPO() -> Etiquetas:
        ...
    
    @abstractmethod
    def compl_repr( _ ) -> str:
        ...
    @abstractmethod
    def repr_simpl( _ ) -> str:
        ...
        
    def __repr__( _ ) -> str:
        ...

'=== TESTES ==='

if __name__== "__main__":
    ...