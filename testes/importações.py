from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

from código_fonte.infra_basic.etiquetas_arvore import Etiquetas


print(Etiquetas.PASTA)

