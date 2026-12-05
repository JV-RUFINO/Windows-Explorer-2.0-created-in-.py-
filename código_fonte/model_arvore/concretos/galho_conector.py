from __future__ import annotations

try:
    from adc_caminho            import Adcionar_Caminhos
except ModuleNotFoundError:
    from .adc_caminho           import Adcionar_Caminhos

Adcionar_Caminhos()

# PASTAS IRMÃS
try:
    from cartão_fruto           import Cartão_fruto             as CF
except ImportError:
    from .cartão_fruto          import Cartão_fruto             as CF

from utilitarios.afiliados      import Afiliados                as AF

# PASTAS PRIMAS
from abstratos.desconhecido     import Possivel_Planta          as PP
from abstratos.identificado     import Planta_Identificada      as PI

# PASTAS PRIMAS-DISTANTES
from codigo_exterior            import Etiquetas
from codigo_exterior            import os_dlc

# IMPORTAÇÕES GERAIS
from os                         import sep
from collections.abc            import Collection               as Coleção
from typing                     import Any , List               as Lista

'=== CÓDIGO REAL ==='

class Galho_conector(PI , Coleção):
    '''
    GALHO_CONECTOR = PASTA
    -
    Galho_conector( "nome_da_pasta" , Cartão_fruto(...) , Galho_conector(...) , ... )
    '''

    def __init__( _ , nome: str , *afiliados: Lista[ CF | Galho_conector ] ) -> None:
        _.afiliados = AF( afiliados ) # aqui ficam os frutos e sub-galhos que este galho possui

        super().__init__( nome )
    
    @staticmethod
    def TIPO() -> Etiquetas:
        return Etiquetas.PASTA
    
    @property
    def frutos( _ ) -> Lista[CF]:
        return _.afiliados.focar(CF.TIPO())
    
    @property
    def galhos( _ ) -> Lista[Galho_conector]:
        return _.afiliados.focar(Galho_conector.TIPO())
    
    @property
    def desconhecido( _ ) -> Lista[PP]:
        return _.afiliados.focar(PP.TIPO())

    @property
    def plantas( _ ) -> Lista[PI]:
        return _.afiliados.focar(PI.TIPO())
    
    @property
    def revisar( _ ) -> dict:
        return _.afiliados.revisar() 
        # {<Etiquetas.ARQUIVO: 1>               : 1, 
        #   <Etiquetas.PASTA: 2>                : 1, 
        #       <Etiquetas.NÃO_IDENTIFICADO: 3> : 0,
        #            <Etiquetas.IDENTIFICADO: 4>: 1}
        
    def atualizar( _ , getcwd = True , destino_incluso = False ) -> Lista[str]:
        V = _.metamorfose(getcwd)
       
        if V[0] != Etiquetas.NÃO_IDENTIFICADO:
            V : list

            return [os_dlc.Linkzin( _.nome , x ) for x in V[1]] if destino_incluso == True else V[1] 
            # COM destino_incluso -> ['antecessor\\exemplo1','antecessor\\exemplo2','antecessor\\exemplo3']
            # SEM destino_incluso -> ['exemplo1' , 'exemplo2' , 'exemplo3']
 
        return []
        
    def __getitem__( _ , item: Any ) -> ...:
        'OBJETIVO: pegar um item dos afiliados dentro do galho'
        # item => a string a ser posta a prova pra ver se tem algum afiliado com esse nome
        item : str ; item : int
        
        resultado = None
        if item in _:
            item : str
            
            for avançado in _.afiliados:
                avançado : CF | Galho_conector | PP
                
                if avançado.nome == item:
                    resultado = avançado
                    
                    break
                
        elif type(item) == int:
            item: int

            if item == len(_.afiliados) or item == -1:
                resultado = _.revisar
            else:
                resultado = _.afiliados[item]
        
        return resultado
            
    def __contains__( _ , coisa: Any ) -> bool:
        'OBJETIVO: averiguar se o objeto em questão existe'
        referencia = _.afiliados if type(coisa) != str else [trouxa.nome for trouxa in _.afiliados] 
            
        if coisa in referencia:
            return True
        
        return False

    def __iter__( _ ):
        return iter(_.afiliados)
    
    def __len__( _ ) -> int:
        return len(_.afiliados)  
    
    def repr_simpl( _ ) -> str:
        começo = '<' ; fim = '>' ; nomezinho = _.nome.split(sep) 
        corpo  = ''  ; corpo += começo
        
        corpo += ' (' + f'...{sep}' * len(nomezinho[:-1]) + nomezinho[-1] + ') '
        
        for frutos in _.afiliados:
            corpo += frutos.repr_simpl()
            corpo += ' , '
        
        corpo += '...'    
        corpo += fim
        
        return corpo
        
        
    def compl_repr( _ ) -> str:
        começo = "<" ; fim = ">" ; espaço = " "
        corpo = "" ; corpo += começo + espaço
    
        corpo += f'({_.nome})' + espaço
        
        for frutos in _.afiliados:
            frutos : CF | Galho_conector | PP | PI

            corpo += {
                Etiquetas.PASTA             : frutos.repr_simpl , 
                Etiquetas.ARQUIVO           : frutos.compl_repr ,
                Etiquetas.NÃO_IDENTIFICADO  : frutos.compl_repr ,
                Etiquetas.IDENTIFICADO      : frutos.compl_repr
                    }[frutos.TIPO()]()
        
            corpo += espaço + ',' + espaço
        
        corpo += str(_.revisar) ; corpo += fim
        
        return (corpo)    
                
    def __repr__( _ ) -> str:
        return super().__repr__()

'=== TESTES ==='

if __name__ == "__main__":
    # BEM VINDO À ÁREA DE TESTES!
    Uno = CF(os_dlc.Linkzin('Zigzag',"Uno_carton"),10)
    Dos = CF("Dos_bonitim",999)
    Tri = PP("12**%$")
    Qua = Galho_conector("Haaahaha", Uno , Dos , Tri)

    
    
    Tipinhos = PP("Tipinhos.py")
    Teste = PP("teste.py")
    Varreduras = PP("varreduras.py")
    
    print(Qua)
    
    