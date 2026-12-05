from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

from    infra_basic.os_pequeninos        import Adcionar_Caminhos
from    infra_basic.etiquetas_arvore     import Etiquetas
import  infra_basic.os_pequeninos        as     os_dlc
