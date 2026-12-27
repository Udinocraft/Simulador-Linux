"""Banco do simulador: uma conta por país, cada uma começa com o salário mínimo local.

Os valores são inteiros em centavos (sem erros de arredondamento de float).
"""
from nucleo import idiomas


class Conta:
    def __init__(self, saldo):
        self.saldo = saldo
        self.extrato = [("Depósito do salário mínimo", None, saldo)]   # (descrição, item, valor)


class Banco:
    def __init__(self):
        self._contas = {codigo: Conta(i.salario) for codigo, i in idiomas.IDIOMAS.items()}

    @property
    def conta(self):
        """Conta do país do idioma atual."""
        return self._contas[idiomas.atual()]

    @property
    def saldo(self):
        return self.conta.saldo

    def preco_local(self, percentual):
        """Preço pelo poder de compra: `percentual` % do salário mínimo do país, arredondado."""
        i = idiomas.dados()
        return max(i.passo, round(i.salario * percentual / 100 / i.passo) * i.passo)

    def debitar(self, valor, descricao, item=None):
        """Desconta `valor` da conta atual. Devolve False (sem descontar) se não houver saldo."""
        if valor <= 0:
            raise ValueError("O valor do débito deve ser positivo.")
        conta = self.conta
        if valor > conta.saldo:
            return False
        conta.saldo -= valor
        conta.extrato.insert(0, (descricao, item, -valor))
        return True
