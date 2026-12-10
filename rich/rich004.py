from rich import print, inspect

class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos
    """
    def __init__(self, id, name, saldo=0):
        self.id = id
        self.titular = name
        self.saldo = saldo
        print(f'Conta {self.id} criada com sucesso! O saldo atual é de R${self.saldo:,.2f}.')

    def __str__(self):
        return f'A conta {self.id} de {self.titular} tem R${self.saldo:,.2f} de saldo.'

    def depositar(self, valor):
        self.saldo += valor
        print(f'Depósito de {valor:,.2f} autorizado na conta {self.id}.')

    def sacar(self, valor):
        if valor > self.saldo:
            print(f'Saque de R${valor:,.2f} NEGADO na conta {self.id}: SALDO INSUFICIENTE.')
        else:
            self.saldo -= valor
            print(f"Saque de {valor:,.2f} autorizado na conta {self.id}.")


c = ContaBancaria(111, 'José', 500)
inspect(c.__getstate__())
# abra o terminal e veja a mágica