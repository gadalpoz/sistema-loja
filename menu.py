import json

produtos = []
clientes = []
vendas = []

def cadastrar_produto():
    print("\n--- Cadastrar produto ---")
    print()
    nome = input("Nome do produto: ")
    tamanho = input("Tamanho (P/M/G): ")
    preco = float(input("Preco: "))
    quantidade = int(input("Quantidade em estoque: "))

    produto = {
        "nome": nome,
        "tamanho": tamanho,
        "preco": preco,
        "quantidade": quantidade,
    }

    produtos.append(produto)
    print(f"produto '{nome}' cadastrado com sucesso!")
    salvar_dados()


def cadastrar_cliente():
    print("\n--- Cadastrar cliente ---")
    print()
    nome = input("Nome do cliente: ")
    telefone = input("Telefone do cliente: ")

    cliente = {
        "nome": nome,
        "telefone": telefone,
    }

    clientes.append(cliente)
    print(f"Cliente '{nome}' cadastrada com sucesso!")
    salvar_dados()


def editar_cliente():
    print ("--- Editar cliente ---")
    print()
    if not clientes:
        print("Nao ha clientes cadastrados.")
        return
    
    nome_buscado = input("Nome do cliente:")
    cliente_encontrado = False
    for cliente in clientes:
        if cliente["nome"] == nome_buscado:
            cliente_encontrado = True
            cliente["nome"] = input("\nNovo nome: ")
            cliente["telefone"] = input("\nNovo telefone: ")
            print(f'\nCadastro de {cliente["nome"]} atualizado com sucesso.')
            break

    if not cliente_encontrado:
        print("Cliente nao encontrado.")
    else:
        salvar_dados()


def ver_estoque():
    print("\n--- Exibir estoque ---")
    print()
    if produtos:
        for produto in produtos:
            print(f'- {produto["nome"]} | Tamanho: {produto["tamanho"]} | Preco: {produto["preco"]:.2f} | Quantidade: {produto["quantidade"]}')
    else:
        print("Nao ha produtos em estoque")


def registrar_venda():
    print("\n--- Registrar venda ---")
    print()
    comprador = input("Nome do cliente: ")
    produto_pesquisado = input("Nome do produto: ")
    produto_encontrado = False

    if not produtos:
        print("Nao ha produtos em estoque.")
        return

    for produto in produtos:
        if produto['nome'] == produto_pesquisado:
            produto_encontrado = True
            if produto['quantidade'] > 0:
                produto['quantidade'] -= 1
                venda = {
                    "comprador":comprador,
                    "produto_vendido":produto_pesquisado,
                }
                vendas.append(venda)
                print(f"Venda registrada! {comprador} comprou {produto_pesquisado}")
            else:
                print(f"Produto {produto_pesquisado} sem estoque.")
            break

    if not produto_encontrado:
        print(f"Produto '{produto_pesquisado}' nao encontrado.")
    salvar_dados()


def editar_produto():
    print("\n--- Editar produto ---")
    print()

    produto_buscado = input("Nome do produto: ")
    produto_encontrado = False

    if produtos:
        for produto in produtos:
            if produto["nome"] == produto_buscado:
                produto_encontrado = True
                print("Nome.")
                print("Tamanho (P/M/G).")
                print("Valor.")
                print("Quantidade em estoque.")
                print("Cancelar edicao.")
                opcao = input("Escolha a opcao que deseja editar: ")
                match opcao:
                    case "1":
                            produto["nome"] = input("Novo nome: ")
                    case "2":
                            produto["tamanho"] = input("Novo Tamanho: ")
                    case "3":
                            produto["preco"] = float(input("Valor atualizado: "))
                    case "4":
                            produto["quantidade"] = int(input("Quantidade em estoque: "))
                    case "5":
                            print("Edicao cancelada...")
                    case _:
                            print("Opcao invalida, tente novamente.")
                            return
        if not produto_encontrado:
             print(f"{produto_buscado} nao foi encontrado.")
    else:
        print("Ainda nao ha produtos cadastrados.")
    salvar_dados()


def remover_produto():
    print("\n--- Remover produto ---")
    print()

    produto_buscado = input("Nome do produto: ")
    produto_encontrado = False

    if not produtos:
        print("Nao ha produtos cadastrados.")
        return
    
    for produto in produtos:
        if produto["nome"] == produto_buscado:
            produto_encontrado = True
            produtos.remove(produto)
            print(f"Produto '{produto_buscado}' removido com sucesso!")
            break
        
    if not produto_encontrado:
        print("Produto nao encontrado.")
    salvar_dados()


def buscar_produto():
    print ("--- Buscar produto ---")
    print()
    
    produto_buscado = input("Nome do produto: ")
    produto_encontrado = False

    if not produtos:
        print("Nao ha produtos cadastrados.")
        return

    for produto in produtos:
        if produto["nome"] == produto_buscado:
            print(f'- {produto["nome"]} | {produto["tamanho"]} | Preco: {produto["preco"]:.2f} | {produto["quantidade"]} em estoque.')
            break

    if not produto_encontrado:
        print(f'{produto_buscado} nao foi encontrado.')


def buscar_cliente():
    print("\n--- Buscar cliente ---")
    print()

    cliente_buscado = input("Nome do cliente: ")
    cliente_encontrado = False

    if not clientes:
        print("Nao ha clientes cadastrados.")
        return

    for cliente in clientes:
        if cliente["nome"] == cliente_buscado:
            cliente_encontrado = True
            print(f'- {cliente["nome"]} | Telefone: {cliente["telefone"]}')
            break
    
    if not cliente_encontrado:
        print(f'{cliente_buscado} nao foi encontrado.')


def listar_clientes():
    print("\n--- Lista de clientes ---")
    if not clientes:
        print("\nNao ha clientes cadastrados.")
        return
    
    for cliente in clientes:
        print(f'- {cliente["nome"]} | Telefone: {cliente["telefone"]}')


def remover_cliente():
    print ("--- Remover cliente ---")
    print()

    if not clientes:
        print ("Nao ha clientes cadastrados.")
        return

    cliente_buscado = input("Nome do cliente: ")
    cliente_encontrado = False

    for cliente in clientes:
        if cliente["nome"] == cliente_buscado:
            cliente_encontrado = True
            clientes.remove(cliente)
            break

    if not cliente_encontrado:
        print(f'{cliente_buscado} nao foi encontrado.')
    else:
        salvar_dados()


def historico_vendas():
    print("\n--- Historico de vendas ---")
    print()

    if not vendas:
        print("Nao ha vendas cadastradas.")
        return
    
    for venda in vendas:
        print(f'- Comprador: {venda["comprador"]} | Produto: {venda["produto_vendido"]}')


def salvar_dados():
    with open("dados.json", "w") as arquivo:
        dados = {
            "produtos": produtos,
            "clientes": clientes,
            "vendas": vendas,
        }
        json.dump(dados, arquivo, indent=4)


def carregar_dados():
    global produtos, clientes, vendas
    try:
        with open("dados.json", "r") as arquivo:
            dados = json.load(arquivo)
            produtos = dados["produtos"]
            clientes = dados["clientes"]
            vendas = dados["vendas"]
    except FileNotFoundError:
        pass




def menu():
    while True:
        print("\n=== Sistema da Loja ===")
        print("1 - Produto")
        print("2 - Cliente")
        print("3 - Vendas")
        print("4 - Sair")

        opcao = input("\nEscolha uma opção: ")

        match opcao:
            case "1":
                print("\n=== Menu ===")
                print("\n1 - Cadastrar produto.")
                print("2 - Buscar produto.")
                print("3 - Editar produto.")
                print("4 - Remover produto.")
                print("5 - Exibir estoque.")
                print("9 - Voltar.")
                opcao = input("\nEscolha uma opcao: ")

                match opcao:
                    case "1":
                        cadastrar_produto()
                    case "2":
                        buscar_produto()
                    case "3":
                        editar_produto()
                    case "4":
                        remover_produto()
                    case "5":
                        ver_estoque()
                    case "9":
                        pass
                    case _:
                        print("Opcao invalida, tente novamente.")
            case "2":
                print("\n=== Menu ===")
                print("\n1 - Cadastrar cliente.")
                print("2 - Buscar cliente.")
                print("3 - Editar cliente.")
                print("4 - Remover cliente.")
                print("5 - Exibir lista de clientes.")
                print("9 - Voltar.")
                opcao = input("\nEscolha uma opcao: ")

                match opcao:
                    case "1":
                        cadastrar_cliente()
                    case "2":
                        buscar_cliente()
                    case "3":
                        editar_cliente()
                    case "4":
                        remover_cliente()
                    case "5":
                        listar_clientes()
                    case "9":
                        pass
                    case _:
                        print("Opcao invalida, tente novamente.")
            case "3":
                print("\n=== Menu ===")
                print("\n1 - Registrar venda.")
                print("2 - Historico de vendas.")
                print("9 - Voltar.")
                opcao = input("\nEscolha uma opcao: ")

                match opcao:
                    case "1":
                        registrar_venda()
                    case "2":
                        historico_vendas()
                    case "9":
                        pass
                    case _:
                        print("Opcao invalida, tente novamente...")

            case "4":
                print("Encerrando o sistema...")
                break
            case _:
                print("Opcao invalida, tente novamente.")


carregar_dados()
menu()