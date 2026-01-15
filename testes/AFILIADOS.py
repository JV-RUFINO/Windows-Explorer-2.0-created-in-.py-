from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

from código_fonte.model_arvore.utilitarios.afiliados import Afiliados
from código_fonte.model_arvore.herda_ident.cartão_fruto import Cartão_fruto
from código_fonte.model_arvore.herda_ident.galho_conector import Galho_conector
from código_fonte.model_arvore.utilitarios.corrente_cartório import Corrente_Cartório

B = Cartão_fruto("Primeiro")
C = Cartão_fruto("Segundo",102482185)
D = Galho_conector("Terceiro",B,C)
M = Galho_conector("Quarto",D,B)

E = Corrente_Cartório(B,C)

A = Afiliados([B,C,D])

Z = Corrente_Cartório(B,C)


print(M.galhos)
