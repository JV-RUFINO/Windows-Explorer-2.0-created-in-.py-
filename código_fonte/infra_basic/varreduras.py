import os

'=== CÓDIGO REAL ==='

def Varredura_Arquivo(caminho: str) ->  int:
    return os.stat(caminho).st_size

def Varredura_Pasta(caminho: str) -> list:           
    conteúdo = os.listdir(os.path.realpath(caminho))
    
    return conteúdo

def Varredura_Inutil(_ : str) -> str:
    return _