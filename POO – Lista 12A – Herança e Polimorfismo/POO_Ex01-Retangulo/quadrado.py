from retangulo import Retangulo


class Quadrado(Retangulo):
    def __init__(self, lado):
        super().__init__(lado, lado)

    def __str__(self):
        return f"Lado: {self.GetBase()}"
