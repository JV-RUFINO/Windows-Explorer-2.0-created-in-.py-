from collections.abc import Coroutine, Iterable
from efieniI import FNI
from cartão_fruto import Cartão_fruto
from galho_conector import Galho_conector,Afiliados


def peneiradorMágico( ) -> Coroutine:
    '''
    Colaborador da ProcuraSUPERsimples, já que ela serve pra processar FNIs.
    Ou seja, ela transforma FNIs em Galhos_conectores ou Cartões_fruto.
    OBS: ela não se encarrega de guardar FNIs não identificados
    '''
    guardador_direcionado = Afiliados()
    while True:
        neblinas : Iterable = yield # receber um iteravel de FNIs. EX: [FNI('a') , FNI('B') , FNI("c") , ...]
        
        for cada in neblinas:
            cada : FNI
            
            meta = filter(lambda x: x != None,
                          [cada.metamorfose( direção ) for direção in (Cartão_fruto , Galho_conector)])

            for x in meta:
                guardador_direcionado.adicionar( x )
                
                break
                
        yield guardador_direcionado
        
def versionador(corrotina: Coroutine, banco: ..., conteudo: ...) -> ...:
    next(corrotina) 
            
    if banco == None:
        banco = corrotina.send(conteudo)
    else:
        corrotina.send(conteudo)
    
    return banco
    
def procura_simples() -> Coroutine:
    '''
    Este é a poderosa função 2 em 1. Uma junção de:
            procuraSUPERsimples 
                com o...
            peneiradorMágico
    A brincadeira funciona assim
    1) Você insere todas as strings que desejar
    2) Ao inserir o Booleano False, todas as strings serão jogadas pra peneira.
    3) Por fim, ao apertar next a função volta normalmente
    '''
    primeira_procura = procuraSUPERsimples( ) ; peneirador = peneiradorMágico( )
    grampeador = None ; banco_peneira = None
    
    while True:
        ticket : str = yield
        
        testes = (ticket != False, ticket == None)
        if any(testes):
            if testes[1] != True:
                grampeador : set = versionador( primeira_procura , grampeador , ticket )
            
            continue
        
        if grampeador != None:
            banco_peneira : Afiliados = versionador( peneirador , banco_peneira , grampeador )
            grampeador.clear()
        
        banco_peneira : Afiliados
        
        yield banco_peneira   
    
def procuraSUPERsimples() -> Coroutine:
    '''
    Versão da procura que serve só pra encaixotar os nomes dados em FNIs
    Não processa nem nada
    '''
    banco = set([])
    while True:
        endereço = yield ; neblina = FNI( endereço )
        
        banco.add(neblina)
        
        yield banco


