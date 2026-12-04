from __future__ import annotations

from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# PASTAS PRIMAS
from codigo_exterior import Etiquetas

# IMPORTAÇÕES GERAIS
from collections.abc import Iterable as Iteravel
from typing          import Any      as Qualquer


'=== CÓDIGO REAL ==='


class Corrente_Cartório:
    'FUNÇÃO: realizar um comando para todos os cartões de uma vez'

    # FUNÇÕES PRINCIPAIS
    def __init__( _ , *cartoes) -> None:
        _.armazenamento = list(cartoes)
        _.comando = ''
    
    def __and__( _ , novo_cartão) -> Corrente_Cartório:
        _.armazenamento.append(novo_cartão)
        
        return _
    
    def __contains__( _ , tentativa : Qualquer) -> bool:
        if Qualquer([tentativa in x for x in _.armazenamento]):
            return True
        
        return False
    
    def __repr__( _ ) -> str:
        return f'{_.repr_simpl()}'

    def __getitem__( _ , item : int):
        return _.armazenamento[item]
    
    def __getattr__( _ , comando_original: str) -> ...:
        'só os nomes que o __getattribute__ não souber vão passar por aqui'
        'RESUMINDO: nome que não existir chega aqui'
                
        return _.execução_unificada( comando_original )
    
    # FUNÇÕES SECUNDARIAS
    def comparação( _ , comparar: Qualquer) -> list:
        return [comparar in x for x in _.armazenamento]
    
    def repr_simpl( _ ) -> str:
        return _.execução_unificada("repr_simpl")
    
    def compl_repr( _ ) -> str:
        return _.execução_unificada("compl_repr")  
    
    def TIPO( _ ) -> Etiquetas:
        return _.execução_unificada('TIPO')
    
    # EXECUÇÃO UNIFICADA(uma função para mandar em todos os componentes)
    def é_função( _ , atributo) -> ...:
        try:
            return atributo()
        except TypeError:
            return atributo
        
    def rodar( _ ) -> Iteravel:
        for cartão in _.armazenamento:
            atributo = getattr(cartão, _.comando) 
            
            yield _.é_função(atributo)
    
    def execução_unificada( _ , nome_comando: str) -> ...:
        _.comando = nome_comando
        
        return [bla for bla in _.rodar()]    


'=== TESTES ==='


if __name__ == "__main__":
    ...