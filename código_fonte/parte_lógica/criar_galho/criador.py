# PASTAS PRIMAS-DISTANTES

from logica_exterior    import Linkzin
from model_arvore       import Galho_conector   as GC

# IMPORTAÇÕES GERAIS

from os                 import makedirs         as crie_diretorios
from os                 import chdir            as mude_diretorios
from os                 import getcwd           as receba_caminho_dir


'=== CÓDIGO REAL ==='


def Criar_Galho(*path_pasta, mudar_path = True) -> None: # literalmente cria uma pasta nova
    comandos = [crie_diretorios]
    
    if mudar_path:
        comandos.append(mude_diretorios)
    
    for movimento in comandos:
        movimento( Linkzin(*path_pasta , act_dir = True) )


'=== TESTES ==='


if __name__ == "__main__":
    path = receba_caminho_dir()

    print(path)