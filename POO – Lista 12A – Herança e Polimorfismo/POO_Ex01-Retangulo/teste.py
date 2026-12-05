from quadrado import Quadrado
from retangulo import Retangulo


print("1 - Retângulo, 2 - Quadrado")
op = input("Escolha uma opção: ")

try:
    if op == "1":
        base = float(input("Valor da base do retângulo: "))
        altura = float(input("Valor da altura do retângulo: "))

        ret = Retangulo(base, altura)
        print(ret)
        print(f"Área: {ret.CalcArea()} - Diagonal: {ret.CalcDiagonal()}")

    elif op == "2":
        lado = float(input("Valor do lado do quadrado: "))

        quad = Quadrado(lado)
        print(quad)
        print(f"Área: {quad.CalcArea()} - Diagonal: {quad.CalcDiagonal()}")

    else:
        print("Opção inválida. Escolha 1 ou 2.")
except ValueError as erro:
    print(f"Entrada inválida: {erro}")
