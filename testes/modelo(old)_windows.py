from collections.abc import Container
from os_pequeninos import Linkzin
import os
from dataclasses import dataclass

@dataclass
class Modelo_Explorer:
    """
    OBJETIVO: Reproduzir a estrutura do Windows Explorer numa linguagem pythonica.
    OBS: O modelo não processa nada, apenas reproduz.
    """
    DADOS_SALVOS : dict # a base para esse modelo foi com os dicionarios
    
    @classmethod
    def criando_infra(xp, pastas: dict) -> dict:
        'transformar endereços de pastas em dicts'
        copy_p = pastas.copy()
        while copy_p != {}:
            menor_pasta : str = min([indice.strip(os.sep) for indice in copy_p])
            
            if menor_pasta not in xp.DADOS_SALVOS:
                valor_pasta = copy_p.get(menor_pasta) # pega o valor dessa chave
                
                xp.DADOS_SALVOS[menor_pasta] = {Linkzin(menor_pasta , end): None for end in valor_pasta}
            
            del copy_p[menor_pasta]
            
        return xp.DADOS_SALVOS
    
    @classmethod
    def inserindo_valores(xp, arquivos: dict) -> dict:
        '2° FASE: pondo os valores dos arquivos nos seus lugares'
        clone_a = arquivos.copy()
        while clone_a != {}:
            endereço_arquivo,valor_arquivo = next(map(lambda x: x , clone_a.items()))
            
            indice_geral = None
            for resul_exp in xp.DADOS_SALVOS.keys():
                if endereço_arquivo in xp.DADOS_SALVOS.get(resul_exp):
                    indice_geral = resul_exp
                    
                    break
            
            if indice_geral == None:
                # significa que não existe pasta pra ele e outra deve ser usada em seu lugar.
                indice_geral = 'SPEC-PASTA' 
                
                if indice_geral not in xp.DADOS_SALVOS:
                    xp.DADOS_SALVOS[indice_geral] = dict([])
                    
            xp.DADOS_SALVOS[indice_geral][endereço_arquivo] = valor_arquivo
            
            del clone_a[endereço_arquivo]
            
        return xp.DADOS_SALVOS
    
    @classmethod
    def embelezando_vitrine(xp, base_pasta: dict):
        RESULTADO = base_pasta
        deletar_chaves = set([])
        
        for nova_chave in RESULTADO.keys():
            for pasta_expecifica in RESULTADO.values():
                if nova_chave in pasta_expecifica:
                    extrair_dict = pasta_expecifica
                    
                    extrair_dict[nova_chave] = RESULTADO[nova_chave]
                    
                    deletar_chaves.add(nova_chave)
                    
                    break
    
        for chave_a_ser_deletada in deletar_chaves:
            RESULTADO.pop(chave_a_ser_deletada)    
    
        return RESULTADO
    
if __name__ == "__main__":
    'BEM VINDO À ÁREA DE TESTES!'
    
    A = Modelo_Explorer({1: 1,2:2})