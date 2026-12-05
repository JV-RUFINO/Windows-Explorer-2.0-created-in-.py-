from __future__ import annotations

try:
    from adc_2_caminho            import Adcionar_Caminhos
except ModuleNotFoundError:
    from .adc_2_caminho           import Adcionar_Caminhos

Adcionar_Caminhos()

# PROCURA ORIGINAL

try:
    from proc_simples   import procura_simples
except ModuleNotFoundError:
    from .proc_simples   import procura_simples

# MODEL ARVORE

from logica_exterior import Galho_conector
from logica_exterior import Cartão_fruto

# IMPORTAÇÕES GERAIS

from collections.abc import Coroutine       as Corrotina


'=== CÓDIGO REAL ==='


def inserir_conteudo(proc_simples : Corrotina, listaDesejos : list , next_imbutido = False) -> None:
    '''
    função suporte para procura simples. Insira varios conteúdos de uma vez.
    
    inserir_conteudo( procura_simples , ['exemplo1','exemplo2',...] )
    -
    '''
    # corrotina_simples = a procura_simples()
    if next_imbutido:
        next(proc_simples)

    for desejo in listaDesejos:
        proc_simples.send(desejo)


def extrair_pesquisa(proc_simples : Corrotina, nome_galho: ...) -> set: # lembra que a procura_simples te manda outro generator?
    '''
    função suporte para procura simples. Extraia a pesquisa pre-feita.


    extrair_pesquisa( procura_simples , Galho_conector/Cartão_fruto/... )
    -
    '''
    escolhidos , resultado  = set([]) , proc_simples.send(nome_galho)
    for r in filter(lambda x: type(x) != type(nome_galho),resultado):
        escolhidos.add(r)
    
    return escolhidos
    

def preencher_galho(galho : Galho_conector, busca_simples: Corrotina,escopo = (Galho_conector,Cartão_fruto)) -> Galho_conector:
    '''
    FUNÇÃO DE NIVEL COMPLEXA(usa todas as funções anteriores)
    objetivo => facilitar a frutificação de um galho
    argumentos:
        galho => Galho_Conector da sua escolha(deve conter nome e estar vazia)
        busca_simples => Se quiser,você já pode mandar uma procura_simples() vazia

    '''
    info_galho = galho.atualizar(getcwd = False , destino_incluso = True)

    inserir_conteudo( busca_simples , 
                          info_galho
                            )

    extracao = []
    for es in escopo:
        extracao = extrair_pesquisa(
                            busca_simples,es)

        for ex_cada in extracao:
            if ex_cada.nome in info_galho:
                galho.afiliados.adicionar(ex_cada)

        next(busca_simples)
                
    return galho


'=== TESTES ==='


if __name__ == "__main__":
    proc = procura_simples()
    '''
    inserir_conteudo(proc,["código_fonte","ambiente-virtual","banco-dados","teste.py"],next_imbutido=True)
    
    print(proc)

    A = extrair_pesquisa(proc, Galho_conector)

    print(A)'''

    next(proc)
    Z = Galho_conector('testes')
    print(Z)
    
    z = Z.atualizar(destino_incluso=True)

    Z = preencher_galho(Z,proc)

    print(Z)

    '''inserir_conteudo(proc,z,next_imbutido=True)

    print(proc.send(Cartão_fruto))'''
    
    
    '''A = set([1,2,3,4])
    print(A)

    for a in A:
        print(a)

    R = proc.send(Galho_conector)
    print(R)

    for r in R:
        print(r)'''

    '''next(proc)
    
    A = Galho_conector('código_fonte')
    print(preencher_galho(A,proc))'''