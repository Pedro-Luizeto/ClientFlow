
import re

clientes = []


def validar_cpf(cpf):
    padrao = r"^\d{3}\.?\d{3}\.?\d{3}-?\d{2}$"
    return bool(re.fullmatch(padrao, cpf))


def validar_email(email):
    padrao = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(padrao, email))


def cadastrar_cliente():

    print("\n=== CADASTRAR CLIENTE ===")

    nome = input("Nome: ").strip()

    if not nome:
        print("Erro: o nome não pode ficar vazio.")
        return

    cpf = input("CPF: ").strip()

    if not validar_cpf(cpf):
        print("Erro: CPF inválido.")
        return

    # Verificar CPF duplicado
    for cliente in clientes:
        if cliente["cpf"] == cpf:
            print("Erro: este CPF já está cadastrado.")
            return

    email = input("E-mail: ").strip()

    if not validar_email(email):
        print("Erro: e-mail inválido.")
        return

    cliente = {
        "nome": nome,
        "cpf": cpf,
        "email": email
    }

    clientes.append(cliente)

    print("Cliente cadastrado com sucesso!")


def listar_clientes():

    print("\n=== CLIENTES CADASTRADOS ===")

    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    for cliente in clientes:
        print(f"Nome: {cliente['nome']}")
        print(f"CPF: {cliente['cpf']}")
        print(f"E-mail: {cliente['email']}")
        print("-" * 30)


def buscar_cliente():

    nome = input("Digite o nome do cliente: ").strip()

    encontrado = False

    for cliente in clientes:

        if cliente["nome"].lower() == nome.lower():

            print("\n=== CLIENTE ENCONTRADO ===")
            print(f"Nome: {cliente['nome']}")
            print(f"CPF: {cliente['cpf']}")
            print(f"E-mail: {cliente['email']}")

            encontrado = True

    if not encontrado:
        print("Cliente não encontrado.")


def remover_cliente():

    cpf = input("Digite o CPF do cliente que deseja remover: ").strip()

    for cliente in clientes:

        if cliente["cpf"] == cpf:

            clientes.remove(cliente)

            print("Cliente removido com sucesso!")
            return

    print("Cliente não encontrado.")



while True:

    print("""
================================
       SISTEMA DE CLIENTES
================================

[1] Cadastrar cliente
[2] Listar clientes
[3] Buscar cliente
[4] Remover cliente
[5] Sair

================================
""")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_cliente()

    elif opcao == "2":
        listar_clientes()

    elif opcao == "3":
        buscar_cliente()

    elif opcao == "4":
        remover_cliente()

    elif opcao == "5":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")
