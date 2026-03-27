usuarios  =[]

def cadastrar():
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    email = input("Digite seu email: ")
    
    usuario = {"nome" : nome , "idade" : idade , "email" : email}
    
    usuarios.append(usuario)
    print("Usuário cadastrado com sucesso.")
    
def listar():
    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
    else:
        for i in range(len(usuarios)):
            u = usuarios[i]
            print(f"{i + 1} - Nome: {u['nome']} | Idade: {u['idade']} | email: {u['email']}")
            print()
            
def buscar():
    nome = input("Digite o nome do usuário desejado.")
    
    for u in usuarios:
        if u["nome"].lower() == nome.lower():
            print("Usuario encontrado.")
            print(u)
        else:
            print("Usuário não encontrado.")

def remover():
    nome = input("Digite o nome do usuário a ser removido.")
    
    for u in usuarios:
        if u["nome"].lower() == nome.lower():
            usuarios.remove(u)
            print("Usuário removido.\n")
        else:
            print("Usuário não encontrado.\n")
            
while True:
    print("========= SISTEMA DE CADASTRO ========")
    print("1 - Cadastrar usuário")
    print("2 - Listar Usuário")
    print("3 - Buscar Usuário")
    print("4 - Remover usuário")
    print("5 - Sair")
    
    opcao = (input("Escolha uma opção: "))
    
    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        buscar()
    elif opcao == "4":
        remover()
    elif opcao == "5":
        print("Saindo")
        break
    
    else:
        print("Opção inválida.")