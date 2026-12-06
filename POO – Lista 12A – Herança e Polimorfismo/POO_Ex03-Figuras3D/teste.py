from esfera import Esfera
from cubo import Cubo

print("1 - Esfera, 2 - Cubo")
op = input("Escolha uma opção: ")

try:
    if op == "1":
        raio = float(input("Raio: "))

        esfera = Esfera(raio)
        print(esfera)
        print(f"Volume da esfera: {esfera.GetVolume()}")

    elif op == "2":
        lado = float(input("Lado: "))

        cubo = Cubo(lado)
        print(cubo)
        print(f"Volume do cubo: {cubo.GetVolume()}")

    else:
        print("Opção inválida. Escolha 1 ou 2.")
except ValueError as erro:
    print(f"Entrada inválida: {erro}")
