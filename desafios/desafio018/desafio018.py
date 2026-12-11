from rich import print
from rich.panel import Panel

class Churrasco():
    consumo:float = 0.4 # Consumo padrão por pessoa em Kg
    preco:float = 60 # Preço do Kg da carne em R$
    def __init__(self, titulo, qtd):
        self.titulo = titulo
        self.participantes = qtd

    def __str__(self):
        return f'Esse é {self.titulo} com {self.participantes} pessoas participando.'

    def calcular_qtd_carne(self) -> float:
        return self.participantes * Churrasco.consumo

    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * self.__class__.preco

    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.participantes

    def analisar(self):
        conteudo = f'Analisando [green]{self.titulo}[/] com [blue]{self.participantes} convidados[/]'
        conteudo += f'\nCada participante comerá {Churrasco.consumo}Kg e cada Kg custa R$ {Churrasco.preco:.2f}'
        conteudo += f'\nRecomendo [blue]comprar {self.calcular_qtd_carne():,.3f}Kg[/] de carne'
        conteudo += f'\nO custo total será de [green]R$ {self.calcular_custo_total():,.2f}[/]'
        conteudo += f'\nCada pessoa pagará [yellow]R$ {self.calcular_custo_individual():,.2f}[/] para participar'
        painel = Panel(conteudo, title=self.titulo, width=60)
        print(painel)

    
c1 = Churrasco('Churrasco dos Amigos', 15)
c1.analisar()