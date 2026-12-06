from figura3d import Figura3D
import math

class Esfera(Figura3D):
    def __init__(self, raio):
        self.set_raio(raio)

    def set_raio(self,raio):
        if raio <= 0:
            raise ValueError("O raio deve ser positivo")
        self.__raio = raio

    def get_raio(self):
        return self.__raio

    def GetVolume(self):
        return (4/3)*math.pi*(self.__raio**3)

    def __str__(self):
        return f"Esfera: raio {self.__raio}"
