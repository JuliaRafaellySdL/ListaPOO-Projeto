from figura3d import Figura3D

class Cubo(Figura3D):
    def __init__(self, lado):
        self.set_lado(lado)

    def set_lado(self, lado):
        if lado <= 0:
            raise ValueError("O lado deve ser maior que zero")
        self.__lado = lado

    def get_lado(self):
        return self.__lado

    def GetVolume(self):
        return self.__lado**3

    def __str__(self):
        return f"Cubo: lado {self.__lado}"

