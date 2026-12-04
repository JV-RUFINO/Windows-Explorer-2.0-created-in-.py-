from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# PASTAS IRMÃS
try:
    from reino_plantae      import Reino_Plantae    as Plantae
except ImportError:
    from .reino_plantae     import Reino_Plantae    as Plantae

# PASTAS PRIMAS-DISTANTES
from codigo_exterior        import Etiquetas
from codigo_exterior        import os_dlc

'=== CÓDIGO REAL ==='

class Possivel_Planta(Plantae):
    '''
    CLASSE ABSTRATA
    -
    Caso: "eu não sei se existe ou não"
    '''

    def __init__( _ , nome: str ) -> None:
        super().__init__(nome)

        _.nome = nome

    @staticmethod
    def TIPO() -> Etiquetas:
        return Etiquetas.NÃO_IDENTIFICADO

    def revelaçao(_ , galho_atual = True) -> list:
        return os_dlc.Verificar_Rapido(os_dlc.Linkzin(_.nome , act_dir = galho_atual))

    def compl_repr(_) -> str:
        return f"* {_.nome} {_.TIPO()} *"

    def repr_simpl(_) -> str:
        return f"* {_.nome} *"

    def __repr__(_) -> str:
        return _.compl_repr()

'=== TESTES ==='

if __name__ == "__main__":
    """from galho_conector import Galho_conector
    
    A = FNI("pasta-aleatoria")
    
    '''B = A.metamorfose(Galho_conector)
    
    print(B)
    '''
    
    Mista = { FNI('1.py') , FNI("2.py") }
    
    B = Galho_conector("A", *Mista)
    
    print(B)"""