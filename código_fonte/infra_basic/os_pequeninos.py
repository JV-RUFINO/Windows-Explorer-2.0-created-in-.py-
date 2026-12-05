# PASTAS IRMÃS

try:
    from .etiquetas_arvore import Etiquetas
    from .varreduras import *
except ImportError:
    from etiquetas_arvore import Etiquetas
    from varreduras import *

# IMPORTAÇÕES GERAIS

from os import path , X_OK , getcwd , access
    

'=== CÓDIGO REAL ==='


def Linkzin(*path_pasta, act_dir = False) -> str: # criar um link igual o Windows Explorer faz
    " Linkzin( 'um' , 'dois' , 'quatro' ) -> 'um\dois\quatro' "
    
    if act_dir:
        current_dir = path.split( getcwd() )
        path_pasta = current_dir + path_pasta
    
    return path.join(*path_pasta)

def Verificar_Rapido(*CDAsimples: str) -> list: #  versão bruta da "Verificar Entidade"
    caminho = Linkzin(*CDAsimples)
    conteudo = Etiquetas.NÃO_IDENTIFICADO
    
    if access(caminho, X_OK): # verifica se conseguiu acessar o arquivo
        conteudo = [ path.isdir(caminho), path.isfile(caminho) ]
            
    return conteudo

def Verificar_Entidade(*CDA: str, getcwd = False, com_conteudo = True) -> list: # procura o elemento e vê se é um arquivo ou diretorio
    " Verificar_Entidade( 'um\dois\quatro' ) -> [ Etiquetas.PASTA/ARQUIVO , ... ] "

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

def Procura_Link(endereço : str) -> list:
    verificação = Verificar_Entidade(endereço,com_conteudo= False)[0]

    if verificação != Etiquetas.NÃO_IDENTIFICADO:
        endereço = path.realpath(endereço)
        
    return [endereço,verificação]

def Adcionar_Caminhos():
    from sys        import path as caminho
    from pathlib    import Path as Caminhozão

    arquivo = Caminhozão(__file__).resolve()
    parente , raiz = arquivo.parent, arquivo.parents[1]
    caminho.append(str(raiz))


'=== TESTES ==='


if __name__ == "__main__":
    Link = getcwd()
    print(Procura_Link('exemplo.txt'))

    print(Verificar_Entidade(Linkzin('código_fonte/infra_basic'),getcwd= True))

    from sys import path as caminho

    print(caminho)

    Adcionar_Caminhos()

    print(caminho)

