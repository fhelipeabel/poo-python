from rich import print
from rich.panel import Panel
from time import sleep

class ControleRemoto:
    def __init__(self):
        self.tv_on = False
        self.ch = 1
        self.vol = 2
        self.design_vol = '\nVOLUME = [on sea_green1]    [/][on white]      [/]'
        self.design_ch = 'CANAL = [white on yellow] 1 [/] 2  3  4  5 '
        self.end = False

    def mostrar_tv(self):
        if not self.tv_on:
            print('\n'*15)
            conteudo = '[red]:no_entry_sign: A TV está desligada[/]\n'
            print(Panel(conteudo, title="[ TV ]", width=30))
        else:
            print('\n'*15)
            conteudo = self.design_ch
            conteudo += self.design_vol
            print(Panel(conteudo, title="[ TV ]", width=30))

    def control(self):
        signal = input(f'[<] CH{self.ch} [>]  [-] VOL{self.vol} [+]  ')
        if signal == '@':
            if self.tv_on:
                self.desligar()
            else:
                self.ligar()
        elif signal == '<':
            self.voltar_canal()
        elif signal == '>':
            self.avancar_canal()
        elif signal == '-':
            self.diminuir_volume()
        elif signal == '+':
            self.aumentar_volume()
        elif signal == '0':
            self.end = True

    def ligar(self):
        self.tv_on = True

    def desligar(self):
        self.tv_on = False

    def avancar_canal(self):
        if self.ch < 5:
            self.ch += 1
        else:
            self.ch = 1
        self.show_ch()

    def voltar_canal(self):
        if self.ch > 1:
            self.ch -= 1
        else:
            self.ch = 5
        self.show_ch()

    def aumentar_volume(self):
        if self.vol < 5:
            self.vol += 1
        self.show_vol()

    def diminuir_volume(self):
        if self.vol > 0:
            self.vol -= 1
        self.show_vol()

    def show_vol(self):
        if self.vol == 0:
            self.design_vol = '\nVOLUME = [on sea_green1][/][on white]    :muted_speaker:    [/]'
        elif self.vol == 1:
            self.design_vol = '\nVOLUME = [on sea_green1]  [/][on white]        [/]'
        elif self.vol == 2:
            self.design_vol = '\nVOLUME = [on sea_green1]    [/][on white]      [/]'
        elif self.vol == 3:
            self.design_vol = '\nVOLUME = [on sea_green1]      [/][on white]    [/]'
        elif self.vol == 4:
            self.design_vol = '\nVOLUME = [on sea_green1]        [/][on white]  [/]'
        elif self.vol == 5:
            self.design_vol = '\nVOLUME = [on sea_green1]          [/][on white][/]'

    def show_ch(self):
        if self.ch == 1:
            self.design_ch = 'CANAL = [white on yellow] 1 [/] 2  3  4  5 '
        elif self.ch == 2:
            self.design_ch = 'CANAL =  1 [white on yellow] 2 [/] 3  4  5 '
        elif self.ch == 3:
            self.design_ch = 'CANAL =  1  2 [white on yellow] 3 [/] 4  5 '
        elif self.ch == 4:
            self.design_ch = 'CANAL =  1  2  3 [white on yellow] 4 [/] 5 '
        elif self.ch == 5:
            self.design_ch = 'CANAL =  1  2  3  4 [white on yellow] 5 [/]'


app = ControleRemoto()
while True:
    app.mostrar_tv()
    app.control()
    if app.end:
        print('[red]Pilhas do controle retiradas.[/]')
        break