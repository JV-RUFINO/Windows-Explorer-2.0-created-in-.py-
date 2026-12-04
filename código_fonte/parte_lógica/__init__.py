from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))


from parte_lógica.procurar_entidade.proc_final import procurar_entidade
from parte_lógica.criar_galho.criador          import Criar_Galho

if __name__ == "__main__":
    ...