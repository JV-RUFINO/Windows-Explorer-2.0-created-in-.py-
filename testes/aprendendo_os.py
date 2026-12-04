print("Hello")

import os
from time import sleep as sp
from os_pequeninos import Linkzin, Faze_Pasta

def Init_Git(text_commit: str) -> None: # inicializa o git aqui
    os.system("git init")
    os.system("git add .")
    os.system(f"git commit -m {text_commit}")
    
    print("git iniciado com sucesso")
    
def Remover_Diretorio(*path_dir, act_path = False):
    ...

def Acessar_Caminho(*path , act_path = False):
    if act_path:
        ...
    


def Temp_Arq():
    Faze_Pasta("calendario","iniciar")
    
    for mês in ["janeiro","fevereiro","março","abril"]:
        Faze_Pasta(mês , mudar_path= False)
        
        with open(f"{Linkzin(mês,mês)}.txt","w") as arquivo :
            arquivo.write("THIS IS ALMOST NOTHING :D")
            
    print("este são as pastas criadas: " + str(os.listdir()))
    sp(2.5)
    
    print("Pronto! Processo concluído com sucesso")

'''
os.rmdir(Linkzin(os.getcwd(),"calendario","finalizar"))
    
Temp_Arq()

bang = os.walk(os.getcwd())

for aaa in bang:
    print(aaa)
'''


