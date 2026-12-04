from Tipinhos import Tipo
from collections.abc import Coroutine
from vitrine_tamanhos import Vitrine_Tamanhos
from os_pequeninos import Procura_Link
from pickle import dumps
from io import BytesIO
from varreduras import *

def Procura_SUPERsimples(Versão: Tipo) -> Coroutine:
    '''
    'Base' ou 'Plumbing' para todas as procuras. É necessario que seja definido qual o Tipo da procura para usa-la.
    Versão ==> Tipo.PASTA // Tipo.ARQUIVO // Tipo.NÃO_IDENTIFICADO
    '''
    
    LinksPegos = set([])
    DadoSimples= dict([])
    
    for template in {(Varredura_Pasta,Tipo.PASTA),(Varredura_Arquivo,Tipo.ARQUIVO),(Varredura_Inutil,Tipo.NÃO_IDENTIFICADO)}:
        if template[1] == Versão:
            func = template[0]
    
            break
        
    while True:
        caminho_simples: str = yield
        
        if caminho_simples != False:
            LinksPegos.add(caminho_simples) 
                
            continue
        
        for W in LinksPegos:
            DadoSimples[W] = func(W)
            
        yield DadoSimples

def Procura_Simples() -> Coroutine: 
    '''
    Versão unificada da Procura_SUPERsimples() , onde não precisa saber, necessariamente, se o alvo 
    é de qual tipo; ou seja, ela reune os 3 tipos disponiveis de procura.
    '''
    Modulos = (Tipo.PASTA,Tipo.ARQUIVO,Tipo.NÃO_IDENTIFICADO)
    Pesquisas = [Procura_SUPERsimples(bang) for bang in Modulos]
    info_coletada = None
    
    Executar_next = True
    while True:
        if Executar_next:
            for bbb in Pesquisas:
                next(bbb)
                
            Executar_next = False
        
        endereço : str = yield
        
        if endereço != False:
            _2passo,_1passo = Procura_Link(endereço)
            
            Pesquisas[Modulos.index(_1passo)].send(_2passo) 
            
            continue
        
        Pesquisas_Processadas = tuple([extração.send(False) for extração in Pesquisas])
        
        if info_coletada == None:
            info_coletada = Vitrine_Tamanhos(*Pesquisas_Processadas)
        else:
            info_coletada.atualizar(*Pesquisas_Processadas)
            
        yield info_coletada
        
        Executar_next = True
        
def Procura_Continua(Funcao_estrutural: Coroutine, desejos : list,just_result = False) -> Vitrine_Tamanhos:
    '''
    DLC da Procura_Simples() para processar multiplos caminhos.
    ex = Procura_Simples() ==> next(ex) ==> Procura_Continua(ex)
    OBS : essa função usa os dados já extraídos da Procura_Simples , caso a função 
    esteja vazia ,a função será retornada de volta com um print de aviso.
    '''
    for exp in desejos:
        Funcao_estrutural.send(exp)
    
    Banco_de_dados : Vitrine_Tamanhos = Funcao_estrutural.send(False) # Resultado_da_Procura(pastas = {},...,resumo ={...,'lixo':0}})
    
    Checkout = BytesIO(None)

    while Checkout.getvalue() != dumps(Banco_de_dados.resumo):
        Checkout = BytesIO(dumps(Banco_de_dados.resumo))
                
        Funcao_estrutural.send(False) # Atualizando!
        
    if just_result:
        return Banco_de_dados
    
    return Funcao_estrutural

if __name__ == '__main__':
    teste_depuração = Procura_Simples()

    next(teste_depuração)

    print(Procura_Continua(teste_depuração,['treinamento_os/varreduras.py','treinamento_os/Tipinhos.py','treinamento_os/cartão_fruto.py'],True))