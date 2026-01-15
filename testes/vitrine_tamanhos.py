import os
from collections.abc import Container
from os_pequeninos import Linkzin

class Vitrine_Tamanhos(Container):
    """
    Objeto que mostra de varias maneiras o resultado das pesquisas de tamanho nos arquivo e pastas.
    Vitrine_Tamanhos(pastas = {'ex':...}, arquivos = {'outro_ex': ...}, lixo = {'bla':...})
    """
    def __init__(self, pastas : dict, arquivos : dict, lixo : dict, indices = ('pastas','arquivos','lixo')) -> None:
        self.pastas   : dict = pastas
        self.arquivos : dict = arquivos
        self.lixo     : set  = set(lixo.values())
        
        self.__indices = indices
    
    def atualizar(self, novas_pastas : dict, novos_arquivos : dict, novo_lixo : set) -> None:
        '''
        Resultado(pasta = {}, arquivos = {}, lixo = set([]), resumo = {...}) <= ATUALIZAR!
        '''
        self.pastas.update(novas_pastas)
        self.arquivos.update(novos_arquivos)
        self.lixo.update(novo_lixo)
    
    @property
    def resumo(self) -> dict:
        return {self.__indices[0]: len(self.pastas), self.__indices[1]: len(self.arquivos), self.__indices[2]: len(self.lixo)}
    
    @property
    def arvore(self) -> dict:
        '''
        {'Rodrigo': {'Anna': 100, 'Gabriel': {'Yuri':100, 'Tiago': 200}}}
        '''
        # Retorna um dict com as pastas e arquivos(sem lixo encontrado) num modelo que simula como os diretorios
        # são postos
        resultado = {} # onde o que vc dejesa será armazenado
        copy_p = self.pastas.copy() ; clone_a = self.arquivos.copy()
        deletar_chaves = set([])
        
        '1° FASE: criando a infraestrutura do resultado usando copy_p(até acabar)'
        while copy_p != {}:
            menor_pasta : str = min([indice.strip(os.sep) for indice in copy_p])
            
            if menor_pasta not in resultado:
                valor_pasta = copy_p.get(menor_pasta) # pega o valor dessa chave
                
                resultado[menor_pasta] = {Linkzin(menor_pasta , end): None for end in valor_pasta}
            
            del copy_p[menor_pasta]
        
        '2° FASE: pondo os valores dos arquivos nos seus lugares'
        while clone_a != {}:
            endereço_arquivo,valor_arquivo = next(map(lambda x: x , clone_a.items()))
            
            indice_geral = None
            for resul_exp in resultado.keys():
                if endereço_arquivo in resultado.get(resul_exp):
                    indice_geral = resul_exp
                    
                    break
            
            if indice_geral == None:
                # significa que não existe pasta pra ele e outra deve ser usada em seu lugar.
                indice_geral = 'SPEC-PASTA' 
                
                if indice_geral not in resultado:
                    resultado[indice_geral] = dict([])
                    
            resultado[indice_geral][endereço_arquivo] = valor_arquivo
            
            del clone_a[endereço_arquivo]
        
        '3° FASE: unindo esses dicionarios numa arvore'
        for nova_chave in resultado.keys():
            for pasta_expecifica in resultado.values():
                if nova_chave in pasta_expecifica:
                    extrair_dict = pasta_expecifica
                    
                    extrair_dict[nova_chave] = resultado[nova_chave]
                    
                    deletar_chaves.add(nova_chave)
                    
                    break
    
        for chave_a_ser_deletada in deletar_chaves:
            resultado.pop(chave_a_ser_deletada)
        
        return resultado
        
    @property
    def caminho(self) -> dict:
        '''
        Resultado(pastas = set([]), arquivos = set([]), lixo = set([]))
        '''
        # retorna uma tupla com todos as strings dos caminhos reais usados no resultado
        # NÃO CONTÉM CONTEÚDO
        return {self.__indices[0]: set(self.pastas.keys()), self.__indices[1]: set(self.arquivos.keys()),self.__indices[2]: self.lixo}
        
    def __contains__(self, __x: str) -> bool:
        ''''
        verifica se um caminho(verdadeiro ou não) está incluido em um dos indices
        '''
        for info in (x for x in self.caminho.values()):
            if __x in info:
                return True
        
        return False
    
    def __len__(self) -> int:
        n = 0
        for resuminho in self.resumo.values():
            n += resuminho
        
        return n
    
    def __repr__(self) -> str:
        return f"Resultado({self.resumo} | total = {len(self)})"
