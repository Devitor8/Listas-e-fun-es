compras = []

while True:
    produto = input("Digite um produto (ou sair para terminar): ")

    if produto == "sair":
        break

    compras.append(produto)

print("\nLista de compras:")

for produto in compras:
    print(produto)