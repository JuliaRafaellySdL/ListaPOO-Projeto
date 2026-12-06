from abc import ABC, abstractmethod

class Figura3D(ABC):
    @abstractmethod
    def GetVolume(self):
        pass