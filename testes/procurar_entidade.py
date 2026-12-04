from model_arvore import Cartão_fruto , Galho_conector

'=== CÓDIGO REAL ==='

def Procura_Com_Memoria(ListASerProcurada: list) -> dict:
    info_coletada = {} # banco de dados que será retornado depois
    
    for endereço in filter(lambda x: x != "__pycache__", ListASerProcurada):
        _1passo = Verificar_Rapido(endereço) # verificação se é um arquivo ou diretorio

        _2passo = 0 # se algo der errado, o resultado será 0(nulo)
        if _1passo != Etiquetas.NÃO_IDENTIFICADO:
            # _1passo ==> [os.isdir(endereço) , os.isfile(endereço)] ==> True / False
            
            _2passo = Verificar_Entidade(endereço, com_conteudo= True)
       
        info_coletada[endereço] = _2passo # EX: {'pasta':[<Tipo.PASTA: 2>, ['blob.txt']],'arquivo.txt': 10}

    return info_coletada

def Verificar_Entidade(*CDA: str, getcwd = False, com_conteudo = True) -> list: # procura o elemento e vê se é um arquivo ou diretorio
    resultado = []
    
    caminho = Linkzin(*CDA) if getcwd == False else Linkzin(*CDA, act_dir = True)
    resposta = Verificar_Rapido(caminho) # ex: [True,False] ou Tipo.NÃO_IDENTIFICADO
    
    if resposta != Etiquetas.NÃO_IDENTIFICADO:
        resultado.append(Etiquetas.PASTA if resposta[0] == True else Etiquetas.ARQUIVO)
        
        if com_conteudo:
            modulos = (Varredura_Pasta,Varredura_Arquivo)
            resultado.append( modulos[resposta.index(True)](caminho = caminho) )
    else:
        resultado.append(resposta)
        
    return resultado

'=== TESTES ==='

if __name__ == '__main__':
    ...