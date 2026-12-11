from rich import print
from rich.panel import Panel

class Churrasco():
    consumo = float(0.4) # Consumo padrão por pessoa em Kg
    preco = float(82.4) # Preço do Kg da carne em R$
    def __init__(self, nome, qtd):
        self.nome = nome
        self.qtd = qtd
        self.consumo_total = Churrasco.consumo * qtd
        self.custo_total = Churrasco.preco * Churrasco.consumo * qtd
        self.custo_por_pessoa = self.custo_total / qtd

    def analisar(self):
        conteudo = f'Analisando [green]{self.nome}[/] com [blue]{self.qtd} convidados[/]'
        conteudo += f'\nCada participante comerá {Churrasco.consumo}Kg e cada Kg custa R$ {Churrasco.preco:.2f}'
        conteudo += f'\nRecomendo [blue]comprar {self.consumo_total:.3f}Kg[/] de carne'
        conteudo += f'\nO custo total será de [green]R$ {self.custo_total:.2f}[/]'
        conteudo += f'\nCada pessoa pagará [yellow]R$ {self.custo_por_pessoa:.2f}[/] para participar'
        print(Panel(conteudo, title=self.nome, width=60))

    
c1 = Churrasco('Churrasco dos Amigos', 15)
c1.analisar()