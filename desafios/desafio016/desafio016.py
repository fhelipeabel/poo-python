from rich import print, inspect

class Funcionario():
    empresa = 'Is Help'
    def __init__(self, nome, setor, cargo):
        # Atributos de Instância
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentar(self) -> str:
        return f'Olá! Eu sou o [blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {Funcionario.empresa}.'

print()
f1 = Funcionario('Fhelipe', 'TI', 'desenvolvedor')
print(f1.apresentar())
# inspect(f1)

f2 = Funcionario('Maria', 'edição e processos', 'designer e video editor')
print(f2.apresentar())
# inspect(f2)

# inspect(Funcionario)