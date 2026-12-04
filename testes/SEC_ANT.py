from galho_conector import Galho_conector , Afiliados
from collections.abc import Coroutine as Corrotina
from proc import procura_simples
    
def procura_continua(corrotina_simples : Corrotina, listaDesejos : list, result = True) -> tuple: # basicamente procura simples no plural
    '''
    DLC da Procura_Simples() para processar multiplos caminhos.
    ex = procura_simples() ==> next(ex) ==> DLContinua(ex, ...)
        corrotina_simples: <generator>
        listaDesejos: [strings, strings, ...]
    '''
    # corrotina_simples = a procura_simples()
    next(corrotina_simples)
    
    if result:
        listaDesejos.append(False)
    
    for exp in listaDesejos:
        informações = corrotina_simples.send(exp)
        
    next(corrotina_simples)    
        
    fim_D_game = ( corrotina_simples , informações )
    
    return fim_D_game # ( <generator> , <generator> )

def extrair_pesquisa(busca_simples : Corrotina, nome_galho: str) -> list: # lembra que a procura_simples te manda outro generator?
    '''
    FUNÇÃO DE NIVEL COMPLEXA(usa todas as funções anteriores)
    objetivo => extrair do banco dentro da busca_simples aquilo desejado
    argumentos:
        busca_simples => A procura_simples() 
        nome_galho => a nome do galho em comum
    '''
    next(busca_simples)
    
    afiliados : Afiliados = busca_simples.send(False)
    
    next(busca_simples)
            
    return [ dentro for dentro in 
                filter(lambda dentro: nome_galho in dentro.nome or nome_galho == dentro.nome, 
                       afiliados) ]

def preencher_galho(galho : Galho_conector, busca_simples: Corrotina = None) -> Galho_conector:
    '''
    FUNÇÃO DE NIVEL COMPLEXA(usa todas as funções anteriores)
    objetivo => facilitar a frutificação de um galho
    argumentos:
        galho => Galho_Conector da sua escolha(deve conter nome e estar vazia)
        busca_simples => Se quiser,você já pode mandar uma procura_simples() vazia
    '''
    if busca_simples == None:
        busca_simples = procura_simples()
        
    next(busca_simples)
    
    força = procura_continua( busca_simples , 
                galho.atualizar(getcwd = False , destino_incluso = True))
    
    for ping in força[1]:
        galho.frutificar(ping)
        
    return galho
    
if __name__ == "__main__":
    'HORA DOS TESTES'
    from os_pequeninos import Linkzin
    
    A = procura_simples()
    
    next(A)
    
    print(extrair_pesquisa(A,'funcional'))
   
    
    
    
    