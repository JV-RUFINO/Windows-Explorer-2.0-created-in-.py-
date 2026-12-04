from interacao_exterior import procurar_entidade, Criar_Galho

'=== CÓDIGO REAL ==='


Lock = True
while Lock:
    print("BEM VINDO AO WINDOWS EXPLORER 2.0")
    print()
    decisao = int(input("""FAÇA SUA DECISAO
    1 -> VERIFICAR ENTIDADE
    2 -> CRIAR PASTA
    3 -> SAIR 
RESULTADO: """))

    if decisao == 1:
        entidade = str(input('insira o nome(completo) da entidade: '))

        try:
            print( procurar_entidade(entidade) )
        except:
            print("OPS! parece que a string deu errado")

    if decisao == 2:
        nova_pasta = str(input("dê o nome da nova pasta: "))

        try:
            Criar_Galho(nova_pasta) 

            print("nova em folha!")
        except:
            print("OPS! parece que a string deu errado")

    if decisao == 3:
        Lock = False

        break


'=== TESTES ==='


if __name__ == "__main__":
    ...