clientes = []
cliente = {} 
for i in range(3):
    cliente["nome"] = input("Digite seu nome:")
    cliente["telefone"] = input("Digite seu telefone:")
    cliente["email"] = input("Digite seu email:")
    cliente["profissão"] = input("Digite seu profissão:")


    # - Por fim, adicione esse dicionário na lista "clientes" com o método append()

    clientes.append(cliente.copy())

for cli in clientes:
    print(cli)
