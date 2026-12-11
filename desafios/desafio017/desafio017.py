from rich import print
from rich.panel import Panel

class Produto():
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f'{self.nome} custa R$ {self.preco:,.2f}'

    def etiqueta(self):
        conteudo = f'{self.nome.center(30, " ")}'
        conteudo += f'{'-' * 30}'
        conteudo += f'\n{f'R$ {self.preco:,.2f}'.center(30, ' ')}'
        etiqueta = Panel(conteudo, width=34, title='Produto', border_style='yellow')
        print(etiqueta)


# Programa principal
p1 = Produto('Iphone 17 Pro Max', 25_000.85)
p2 = Produto('Notebook Gamer', 8_000.00)

p1.etiqueta()
p2.etiqueta()