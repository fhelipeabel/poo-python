from rich import print
from rich.panel import Panel

class ControleRemoto:
    ch_min = 1
    ch_max = 6
    vol_min = 1
    vol_max = 10

    def __init__(self, canal=1, volume=4):
        self.tv_on = False
        self.volume_atual = volume
        self.canal_atual = canal

    def ligar_desligar(self):
        self.tv_on = not self.tv_on

    def canal_mais(self):
        if self.tv_on:
            if self.canal_atual == ControleRemoto.ch_max:
                self.canal_atual = ControleRemoto.ch_min
            else:
                self.canal_atual += 1

    def canal_menos(self):
        if self.tv_on:
            if self.canal_atual == ControleRemoto.ch_min:
                self.canal_atual = ControleRemoto.ch_max
            else:
                self.canal_atual -= 1

    def volume_mais(self):
        if self.tv_on:
            if self.volume_atual != ControleRemoto.vol_max:
                self.volume_atual += 1

    def volume_menos(self):
        if self.tv_on:
            if self.volume_atual != ControleRemoto.vol_min:
                self.volume_atual -= 1

    def mostrar_tv(self):
        if not self.tv_on:
            conteudo = f'[red]:no_entry_sign: A TV está desligada[/]\n'
        else:
            conteudo = f'CANAL  = '
            for canal in range(ControleRemoto.ch_min, ControleRemoto.ch_max + 1):
                if canal == self.canal_atual:
                    conteudo += f'[yellow on yellow] {canal} [/]'
                else:
                    conteudo += f' {canal} '

            conteudo += f'\nVOLUME = '
            for volume in range(ControleRemoto.vol_min, ControleRemoto.vol_max + 1):
                if volume <= self.volume_atual:
                    conteudo += f'[black on cyan]  [/]'
                else:
                    conteudo += f'[black on white]  [/]'

        tv = Panel(conteudo, title='TV', width=45)
        print(tv)


c = ControleRemoto(1, 4)
while True:
    c.mostrar_tv()
    opcao = str(input(f'< CH{c.canal_atual} >     - VOL{c.volume_atual} + '))
    match opcao:
        case '0':
            break
        case '@':
            c.ligar_desligar()
        case '>':
            c.canal_mais()
        case '<':
            c.canal_menos()
        case '-':
            c.volume_menos()
        case '+':
            c.volume_mais()
    print('\n' * 10)