from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# MODELO ARVORE

from logica_exterior import Possivel_Planta          as FNI # Fruto Não Identificado
from logica_exterior import Planta_Identificada      as Identificada

# ETIQUETAS

from logica_exterior import Etiquetas

# IMPORTAÇÕES GERAIS

from collections.abc import Coroutine , Generator , Iterable

'=== CÓDIGO REAL ==='

def corrotina_basica(corrotina) -> Coroutine:
    def funcao(exigencia) -> Coroutine:
        while True:
            entrada = yield
            
            yield corrotina(entrada , exigencia)

    return funcao


@corrotina_basica
def criaFNI( entrada: str , exigencia = None) -> Coroutine:
    '''
    corrotina mais simples: apenas transforma strings em FNIs

    EX = criaFNI() -> next(EX) -> EX.send('exemplo')
    -
    '''
    return FNI( entrada )


@corrotina_basica
def bancoDIdent( entrada :  FNI , exigencia : set) -> Coroutine: # banco de dados
    '''
    banco de dados que recebe FNI e os transforma em Identificados. Descartar os que continuarem FNI

    EX = bancoDIdent() -> next(EX) -> EX.send(FNI)
    -
    '''
    fni   : FNI = entrada   #  * exemplo1 Etiquetas.NÃO_IDENTIFICADO *
    banco : set = exigencia # {* exemplo1 Etiquetas.IDENTIFICADO *, ...}

    if fni.revelaçao() != Etiquetas.NÃO_IDENTIFICADO:
        banco.add(Identificada(fni.nome)) 

    return banco
        
        
@corrotina_basica
def peneiradorMagico( entrada : Identificada , exigencia: ... ) -> Coroutine: # peneira as informações
    '''
    Peneire os Identificados de acordo com a versão que desejar. Cartão, Galho...escolha o que preferir

    EX = peneiradorMagico(Cartão_fruto) -> next(EX) -> EX.send(Identificada("exemplo"))
    -
    '''
    ident  : Identificada = entrada   # * exemplo1 Etiquetas.IDENTIFICADO * 
    versão : ...          = exigencia # Cartão_Fruto / Galho_Conector / ...

    if versão.TIPO() == ident.metamorfose()[0]:
        return versão(ident.nome) 

    return ident  
        

def multiplicador( corrotina : Coroutine , necessidade : Iterable ) -> Generator: # para executar multiplos sends de uma vez só
    'return map(lambda x: corrotina.send(x) , necessidade)'

    for passo in necessidade:
        yield corrotina.send(passo)

        next(corrotina)

# FOCO DO ARQUIVO -- PROCURA SIMPLES

def procura_simples() -> Coroutine:
    '''
    EX = procura_simples() -> next(EX) -> EX.send('exemplo') -> RESULTADO = EX.send(Galho_conector) -> { ... } ...
    -
    '''
    banco = set([]) # guardador dos Identificados

    criador       = criaFNI(exigencia     = None ) ; next(criador)       # cria FNI
    identificador = bancoDIdent(exigencia = banco) ; next(identificador) # Identifica os FNIs
    transformador = peneiradorMagico                                     # transforma os Identificados em classes superiores

    while True:
        endereço : str = yield
        
        if type(endereço) == str:
            criacao = criador.send( endereço )  ; next(criador)
            identificador.send( criacao )       ; next(identificador)
            
            continue
        
        trans = transformador(endereço) ; next(trans)

        resultado = set([])
        for fracao in banco:
            resultado.add(trans.send(fracao)) ; next(trans)

        yield resultado

'=== TESTES ==='

if __name__ == "__main__":
    ...
    
        
        
    
        
    