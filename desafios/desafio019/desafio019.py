from rich import print
from time import sleep

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas
        self.atual = 1

        print(f":open_book: [blue]Você acabou de abrir o livro '[red]{self.titulo}[/]' que tem [green]{self.paginas}[/] páginas no total. Você agora está na [yellow]página {self.atual}[/][/]")

    def avancar_paginas(self, avanco=1):
        cont = 0
        for p in range(self.atual, self.atual + avanco):
            if not self.fim_do_livro():
                self.atual += 1
                print(f'Pág{self.atual} :arrow_forward:', end=" ")
                sleep(0.2)
                cont += 1
        print(f'[blue]Você avançou {cont} páginas e agora está na [yellow]página {self.atual}[/][/]')
        if self.fim_do_livro():
            print(f'[red] :closed_book: Você chegou ao final do livro "{self.titulo}"[/]')

    def fim_do_livro(self):
        return True if self.atual == self.paginas else False


l1 = Livro('10 Coisas Que Aprendi', 20)
l1.avancar_paginas(5)
l1.avancar_paginas(10)
l1.avancar_paginas(50)