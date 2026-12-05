import math


class Retangulo:
    def __init__(self, b, h):
        self.set_b(b)
        self.set_h(h)

    def set_b(self, b):
        b = float(b)
        if b <= 0:
            raise ValueError("A base deve ser maior que zero")
        self.__b = b

    def set_h(self, h):
        h = float(h)
        if h <= 0:
            raise ValueError("A altura deve ser maior que zero")
        self.__h = h

    def GetBase(self):
        return self.__b

    def GetAltura(self):
        return self.__h

    def CalcArea(self):
        return self.__b * self.__h

    def CalcDiagonal(self):
        return math.hypot(self.__b, self.__h)

    def __str__(self):
        return f"Base: {self.__b} - Altura: {self.__h}"
