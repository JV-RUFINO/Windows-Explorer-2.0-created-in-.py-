from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

from model_arvore import Cartão_fruto, Galho_conector, Corrente_Cartório, Planta_Identificada , Possivel_Planta

from infra_basic.etiquetas_arvore import Etiquetas

from infra_basic.os_pequeninos import Verificar_Entidade , Linkzin , Adcionar_Caminhos

if __name__ == "__main__":
    ...