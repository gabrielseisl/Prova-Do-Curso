def aplicar_desconto():
    preco=float(input("insira o preço de um produto: "))
    percenutal=float(input("insira o % de desconto: "))
    desconto=float(preco*(percenutal/100))
    valor_final=float(preco-desconto)
    print(valor_final)
    
while True:    
    print("------Menu------")
    print("1-Desconto")
    print("2-Sair")
    escolha=(input("qual sua escolha: "))
    if escolha=="1":
        for i in range(3):
            aplicar_desconto()
    elif escolha== "2":
        break
    else:
        print("escolha")