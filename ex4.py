numero=""

while numero != "23":
    numero=int(input("digite o numero: "))
    if numero>23:
        print("menos")
    elif numero<23:
        print("mais")
    else:
        print("Acesso Liberado!!!!!!!!!!!!")
        break