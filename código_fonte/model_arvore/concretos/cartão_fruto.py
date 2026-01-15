from __future__ import annotations

from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# PASTAS IRMÃS
from abstratos.identificado         import Planta_Identificada as Identificado
from utilitarios.corrente_cartório  import Corrente_Cartório   as CC

# PASTAS PRIMAS
from codigo_exterior                import Etiquetas

# IMPORTAÇÕES GERAIS
from typing                         import Any as Qualquer

'=== CÓDIGO REAL ==='

class Cartão_fruto(Identificado):
    '''
    CARTÃO_FRUTO = ARQUIVO
    -
    Cartão_fruto( "nome_do_arquivo" , conteudo = ... ) 
    '''

    'PRINCIPAIS'
    def __init__( _ , nome, conteúdo = 0, operador = None) -> None:
        super().__init__(nome)
        
        _.conteúdo  : int  = conteúdo # Representa o conteúdo que o arquivo tem
        
    'VALORES'
    @staticmethod
    def TIPO():
        return Etiquetas.ARQUIVO
    
    @property
    def nome( _ ) -> str:
        return _.genealogista.nome
    
    def __and__( _ , other: Cartão_fruto) :
        return CC( _ , other)
    
    def __contains__( _ , tentativa : Qualquer) -> bool:
        procurados = (_.nome, _.conteúdo, _.genealogista.apelido , _.genealogista.parentesco)
        
        return Qualquer([tentativa == verdadeiro for verdadeiro in procurados])
    
    def repr_simpl( _ ) -> str:
        return f'| ...\{_.genealogista.apelido} : {_.conteúdo} |'
    
    def compl_repr( _ ) -> str:
        return f'| {_.genealogista.apelido}: nome = "{_.nome}" & carga = {_.conteúdo} |'
    
    def __repr__( _ ) -> str:
        return _.compl_repr()

'=== TESTES ==='   

if __name__ == "__main__":
    # BEM VINDO À ÁREA DE TESTES!
    B = Cartão_fruto('A',100)
    D = Cartão_fruto("B",101)
    
    print(D)
    
    '''C = B & B & D
    
    print(C.comparação(101))'''
    
    from typing import List
    
    uno = List[int]