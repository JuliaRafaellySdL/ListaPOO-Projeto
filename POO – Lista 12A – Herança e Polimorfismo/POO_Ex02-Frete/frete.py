class Frete:
    def __init__(self, distancia, peso):
        self.set_distancia(distancia)
        self.set_peso(peso)

    def set_distancia(self, distancia):
        if distancia <= 0:
            raise ValueError("A distância deve ser maior que zero")
        self.__distancia = distancia

    def set_peso(self,peso):
        if peso <= 0:
            raise ValueError("O peso deve ser maior que zero")
        self.__peso = peso

    def get_distancia(self):
        return self.__distancia

    def get_peso(self):
        return self.__peso

    def ValorFrete(self):
        return self.__peso*self.__distancia*0.01

    def __str__(self):
        return f"Distância: {self.__distancia}Km - Peso: {self.__peso}Kg"

    
