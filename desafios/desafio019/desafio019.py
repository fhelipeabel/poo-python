class Livro():
    p_atual = 1
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas

    def __str__(self):
        return f'Você acabou de abrir o livro {self.titulo} que tem {self.paginas} páginas no total. Você agora está na página {self.__class__.p_atual}'

    def avancar_paginas(self):
        print()


l1 = Livro('10 Coisas Que Aprendi', 20)