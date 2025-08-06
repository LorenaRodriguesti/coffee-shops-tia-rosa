# Sistema de Gerenciamento - Coffee Shops Tia Rosa

clientes = []
produtos = []
pedidos = []

def menu_principal():
    while True:
        print("\n=== COFFEE SHOPS TIA ROSA ===")
        print("1. Cadastrar cliente")
        print("2. Cadastrar produto")
        print("3. Fazer pedido")
        print("4. Ver clientes")
        print("5. Ver produtos")
        print("6. Ver pedidos")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            cadastrar_produto()
        elif opcao == "3":
            fazer_pedido()
        elif opcao == "4":
            listar_clientes()
        elif opcao == "5":
            listar_produtos()
        elif opcao == "6":
            listar_pedidos()
        elif opcao == "0":
            print("Saindo... Obrigada por usar o sistema!")
            break
        else:
            print("Opção inválida. Tente novamente.")

def cadastrar_cliente():
    nome = input("Nome do cliente: ")
    telefone = input("Telefone: ")
    cliente = {"nome": nome, "telefone": telefone}
    clientes.append(cliente)
    print(f"Cliente '{nome}' cadastrado com sucesso!")

def cadastrar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço: R$ "))
    produto = {"nome": nome, "preco": preco}
    produtos.append(produto)
    print(f"Produto '{nome}' cadastrado com sucesso!")

def fazer_pedido():
    if not clientes or not produtos:
        print("É necessário ter pelo menos um cliente e um produto cadastrados.")
        return

    listar_clientes()
    cliente_index = int(input("Selecione o número do cliente: "))
    cliente = clientes[cliente_index]

    listar_produtos()
    produto_index = int(input("Selecione o número do produto: "))
    produto = produtos[produto_index]

    pedido = {"cliente": cliente["nome"], "produto": produto["nome"], "valor": produto["preco"]}
    pedidos.append(pedido)
    print(f"Pedido registrado: {cliente['nome']} pediu {produto['nome']} - R$ {produto['preco']}")

def listar_clientes():
    print("\n=== CLIENTES ===")
    for i, cliente in enumerate(clientes):
        print(f"{i}. {cliente['nome']} - {cliente['telefone']}")

def listar_produtos():
    print("\n=== PRODUTOS ===")
    for i, produto in enumerate(produtos):
        print(f"{i}. {produto['nome']} - R$ {produto['preco']}")

def listar_pedidos():
    print("\n=== PEDIDOS ===")
    for i, pedido in enumerate(pedidos):
        print(f"{i}. Cliente: {pedido['cliente']} | Produto: {pedido['produto']} | Valor: R$ {pedido['valor']}")

# Início do programa
menu_principal()
