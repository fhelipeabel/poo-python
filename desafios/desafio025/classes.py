from abc import ABC, abstractmethod

class Transporte(ABC):
    def __init__(self, dist):
        self.distancia = dist

    @abstractmethod
    def calc_frete(self):
        pass