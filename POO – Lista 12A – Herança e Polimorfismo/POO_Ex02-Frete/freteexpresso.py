from frete import Frete

class FreteExpresso(Frete):
    def __init__(self, distancia, peso, seguro):
        super().__init__(distancia, peso)
        self.set_seguro(seguro)

    def set_seguro(self, seguro):
        if seguro <= 0:
            raise ValueError("O valor do seguro deve ser positivo")
        self.__seguro = seguro

    def get_seguro(self):
        return self.__seguro

    def ValorFrete(self):
        frete= super().ValorFrete()
        return (2*frete)+(0.01*self.__seguro)

    def __str__(self):
        return (
            f"Distância: {self.get_distancia()}Km - "
            f"Peso: {self.get_peso()}Kg - Seguro: {self.__seguro}"
        )
