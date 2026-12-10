from rich import print
from rich.table import Table
from rich.panel import Panel

class Produto():
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def etiqueta(self):
        conteudo = f'\n{self.nome.center(30, " ")}'
        conteudo += f'\n{'-' * 30}'
        conteudo += f'\n{f'R$ {self.preco:,.2f}'.center(30, ' ')}'
        caixa = Panel(conteudo, width=34, title='Produto')
        print(caixa)


p1 = Produto('Iphone 17 Pro Max', 25_000.85)
p2 = Produto('Notebook Gamer', 8_000.00)

p1.etiqueta()
p2.etiqueta()