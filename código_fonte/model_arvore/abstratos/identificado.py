from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# PASTAS IRMÃS
try:
    from reino_plantae      import Reino_Plantae    as Angiosperma
except ImportError:
    from .reino_plantae     import Reino_Plantae    as Angiosperma

# PASTAS PRIMAS
from utilitarios.genealogista import Genealogista_Vegetal

# PASTAS PRIMAS-DISTANTES
from codigo_exterior import Etiquetas
from codigo_exterior import os_dlc

'=== CÓDIGO REAL ==='

class Planta_Identificada(Angiosperma):
    '''
    CLASSE ABSTRATA
    -
    Caso: "Eu sei que existe mas não consigo dicernir se é planta ou galho"
    '''
    
    def __init__( _ , nome: str ) -> None:
        super().__init__(nome)

        _.genealogista = Genealogista_Vegetal(nome)

    @property
    def nome( _ ) -> str:
        return _.genealogista.nome

    @staticmethod
    def TIPO() -> Etiquetas:
        return Etiquetas.IDENTIFICADO

    def metamorfose( _ , getcwd = True) -> list:
        return os_dlc.Verificar_Entidade( os_dlc.Linkzin( _.nome , act_dir = getcwd ) )

    def compl_repr(_) -> str:
        return f"* {_.genealogista.nome} {_.TIPO()} *"

    def repr_simpl(_) -> str:
        return f"* {_.genealogista.nome} *"

    def __repr__(_) -> str:
        return _.compl_repr()

'=== TESTES ==='

if __name__ == "__main__":
    ...