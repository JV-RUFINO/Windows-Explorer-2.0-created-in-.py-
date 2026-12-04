from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))


# CONCRETOS

from model_arvore.concretos.cartão_fruto        import Cartão_fruto     
from model_arvore.concretos.galho_conector      import Galho_conector

# ABSTRATOS

from model_arvore.abstratos.desconhecido        import Possivel_Planta
from model_arvore.abstratos.identificado        import Planta_Identificada

# UTILITARIOS

try:
    from utilitarios.corrente_cartório              import Corrente_Cartório
    from utilitarios.afiliados                      import Afiliados
except ImportError:
    from .utilitarios.corrente_cartório              import Corrente_Cartório
    from .utilitarios.afiliados                      import Afiliados
    

if __name__ == '__main__':
    ...

    


