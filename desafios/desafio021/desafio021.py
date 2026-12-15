from rich import print

class Caneta:
    def __init__(self, cor='azul'):
        self.cor = cor
        self.tampa = True

        match self.cor:
                case 'azul':
                    self.cor = 'blue'
                case 'vermelha':
                    self.cor = 'red'
                case 'verde':
                    self.cor = 'green'

    def escrever(self, texto):
        if not self.tampa:
            print(f'[{self.cor}]{texto}[/]', end=" ")
        else:
            print(f':no_entry_sign: A [{self.cor}]caneta[/] está tampada!')

    def destampar(self):
        self.tampa = False

    def tampar(self):
        self.tampa = True

    def quebrar_linha(self, qtd_linhas):
        for c in range(qtd_linhas):
            print()


c1 = Caneta('azul')
c2 = Caneta('vermelha')
c3 = Caneta('verde')

c1.destampar()
c2.destampar()
c3.destampar()

c1.quebrar_linha(1)
c1.escrever('Olá, tudo bem?')
c1.quebrar_linha(1)
c2.escrever('Olá, Gafanhoto!')
c1.quebrar_linha(1)
c3.escrever('Vamos exercitar!')
c1.quebrar_linha(2)

c1.tampar()
c2.tampar()
c3.tampar()

c1.escrever('Olá, tudo bem?')
c2.escrever('Olá, Gafanhoto!')
c3.escrever('Vamos exercitar!')