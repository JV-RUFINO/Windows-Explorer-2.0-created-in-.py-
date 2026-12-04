from __future__ import annotations

from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# PASTAS ESTRANGEIRAS
from codigo_exterior import Etiquetas

# IMPORTAÇÕES GERAIS
from collections.abc import Generator as Gerador     , Sized
from typing          import List      as Lista       , Any 
from dataclasses     import dataclass as modeloDados , field as variavel


'=== CÓDIGO REAL ==='


@modeloDados
class Afiliados(Sized):
    'FUNÇÃO: adcionar ao galho_conector a capacidade de guardar plantas(Galho_conector/Cartão_fruto)'
    
    __afiliados : Lista = variavel(default_factory = list)
    
    def __post_init__( _ ):
        _.__afiliados = list(_.__afiliados)
    
    def revisar( _ ) -> dict: # OBJETIVO: verificar a quantidade de sub-galhos, frutos e FNIs que esse galho tem
        banco = []
        
        for cada in _.__afiliados:
            banco.append(cada.TIPO())
        
        return {
            Etiquetas.ARQUIVO           : banco.count(Etiquetas.ARQUIVO) , 
            Etiquetas.PASTA             : banco.count(Etiquetas.PASTA) ,
            Etiquetas.NÃO_IDENTIFICADO  : banco.count(Etiquetas.NÃO_IDENTIFICADO),
            Etiquetas.IDENTIFICADO      : banco.count(Etiquetas.IDENTIFICADO)
            }
    
    def adicionar( _ , novo: Any ) -> None:
        _.alterar_afiliados(_.__afiliados.append , novo)
    
    def remover( _ , antigo : Any = None ) -> None:
        if antigo == None:
            _.__afiliados.clear()
        else:
            _.alterar_afiliados(_.__afiliados.remove , antigo)
            
    def alterar_afiliados( _ , metodo , fruto: Any ) -> None:
        todos_tipos = [Etiquetas.ARQUIVO,Etiquetas.PASTA,Etiquetas.NÃO_IDENTIFICADO, Etiquetas.IDENTIFICADO]
        tipo_novo   : Etiquetas = fruto.TIPO()
        
        for x in todos_tipos:
            if tipo_novo == x:
                metodo( fruto )
                
                break
   
    def focar( _ , tipo: Etiquetas ) -> list:
        return [cada for cada in 
                filter(lambda x: x.TIPO() == tipo, 
                       _.__afiliados)]
    
    def __getitem__( _ , item: int ) -> object:
        return _.__afiliados[item]
    
    def __iter__( _ ) -> Gerador:
        return map(lambda  x : x , _.__afiliados)

    def __len__( _ ) -> int:
        return len(_.__afiliados)


'=== TESTES ==='


if __name__ == "__main__":
    print(Afiliados())
