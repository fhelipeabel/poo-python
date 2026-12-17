from classes import *
from rich import inspect

q1 = Quadrado(4, 50)
q1.perimetro()

c1 = Circulo(4, 50)
c1.perimetro()


def main():
    p1 = Circulo(12)
    
    print(f'Perímetro = {p1.perimetro():.1f}')
    print(f'Área = {p1.area():.1f}')


if __name__ == '__main__':
    main()