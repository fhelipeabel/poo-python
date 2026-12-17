from abc import ABC, abstractmethod

class Poligono(ABC):
    def __init__(self, qtd_lados):
        self.qtd_lados = qtd_lados
        
    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Quadrado(Poligono):
    def __init__(self, lado, qtd_lados=4):
        super().__init__(qtd_lados)
        self.lado = lado

    def perimetro(self):
        return self.lado * self.qtd_lados

    def area(self):
        return self.lado ** 2

class Circulo(Poligono):
    def __init__(self, raio, qtd_lados=0):
        super().__init__(qtd_lados)
        self.raio = raio

    def perimetro(self):
        return self.raio * (3.14159 * 2)

    def area(self):
        return 3.14159 * (self.raio ** 2)