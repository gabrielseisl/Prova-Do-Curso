def classificar_idade():

    idade=int(input("qual sua idade vacilão?: "))
    if idade<12:
            print("criança,ainda não pode trabalhar")
    elif idade==13 or idade <=17:
            print("adolescente,meio ilegal dependendo do lugar mais pode trabalhar")
    elif idade==18 or idade<=59:
            print("adulto,pode trabalhar")
    else:
            print("idoso,se aposenta ai po")

while True:
    print("1-veja sua idade, 2-sair")
    escolha=(input("escolha: "))
    if escolha == "1":
        classificar_idade()    
    elif escolha== "2":
        break
    else:
        print("escolha")