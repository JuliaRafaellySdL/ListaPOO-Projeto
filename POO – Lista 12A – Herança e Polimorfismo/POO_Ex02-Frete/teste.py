from frete import Frete
from freteexpresso import FreteExpresso


print("1 - Frete, 2 - Frete Expresso")
op = input("Escolha uma opção: ")

try:
    if op == "1":
        distancia = float(input("Distância: "))
        peso = float(input("Peso: "))

        frete = Frete(distancia, peso)
        print(frete)
        print(f"Valor do frete: {frete.ValorFrete()}")

    elif op == "2":
        distancia = float(input("Distância: "))
        peso = float(input("Peso: "))
        seguro = float(input("Seguro: "))

        frete = FreteExpresso(distancia, peso, seguro)
        print(frete)
        print(f"Valor do frete expresso: {frete.ValorFrete()}")

    else:
        print("Opção inválida. Escolha 1 ou 2.")
except ValueError as erro:
    print(f"Entrada inválida: {erro}")
