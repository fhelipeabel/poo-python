from rich import print
from rich.panel import Panel

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = list()

    def add_favoritos(self, jogo):
        self.favoritos.append(jogo)

    def ficha(self):
        conteudo = f'Nome real: [black on white] {self.nome} [/]'
        conteudo += f'\nJogos favoritos:'
        self.favoritos.sort()
        for jogo in self.favoritos:
           conteudo += f'\n:video_game: [blue]{jogo}[/]'
        ficha = Panel(conteudo, title=f'Jogador <{self.nick}>', width=40)
        print(ficha)


j1 = Gamer('Fabrício da Silva', 'detonator2025')
j1.add_favoritos('Mário Bros')
j1.add_favoritos('Sonic')
j1.add_favoritos('God of War')
j1.add_favoritos('Fortnite')
j1.ficha()

j2 = Gamer('Olívia Souza', 'peach_raivosa')
j2.add_favoritos('Mario Bros')
j2.add_favoritos('Call of Duty')
j2.ficha()

j3 = Gamer('Fhelipe Abel', 'FheliPro BR')
j3.add_favoritos('Resident Evil')
j3.add_favoritos('Valorant')
j3.add_favoritos('Clash Of Clans')
j3.add_favoritos('Agar.io')
j3.add_favoritos('Midnight Club 3')
j3.add_favoritos('DBZ Budokai Tenkaichi III')
j3.add_favoritos('Call Of Duty')
j3.add_favoritos('Top Gear II')
j3.ficha()