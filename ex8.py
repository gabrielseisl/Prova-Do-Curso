alunos=[]

def listar():
    if len(alunos) == 0:
        print("Nenhum aluno cadastrado!")
    else:
        for i,nome in enumerate(alunos, 1):
            print(f"{i}.{nome}")
            
def cadastrar():
    print("Cadastrar Alunos")
    aluno=(input("Aluno novo: "))
    alunos.append([aluno])


def remover(alunos):
    if alunos=="":
        print("Nenhuma aluno para remover.")
        return alunos
    
    print("Alunos:")
    for i, aluno in enumerate(alunos):
        print(f"{i+1} - {aluno}")
        
    escolha = int(input("Digite o aluno que deseja remover: "))
    indice = escolha - 1
    
    if 0 <= indice < len(alunos):
        print(f"Aluno '{alunos[indice]}' removida com sucesso!")
        del alunos[indice]
    else:
        print("Número inválido.")

    return alunos

while True:
    print('\n1 - Adicionar 2 - Remover 3 - Listar 4 - Sair')
    
    opcao = input('Escolha: ')

    if opcao == "3":
        listar()
    elif opcao == "1":
        cadastrar()
    elif opcao == "2":
        remover(alunos)
    elif opcao == "4":
        print("Saindo")
        break