class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self._titular = titular
        self._saldo = saldo_inicial
    
    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        if 0 < valor <= self._saldo:
            self._saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso.")
        else:
            print("Saldo insuficiente ou valor inválido.")

    def exibir_saldo(self):
        print(f"Titular: {self._titular} | Saldo atual: R${self._saldo:.2f}")

    # Método adicional para obter saldo (getter)
    @property
    def saldo(self):
        return self._saldo
    
    # Método adicional para obter titular (getter)
    @property
    def titular(self):
        return self._titular


# Exemplo de uso:
if __name__ == "__main__":
    # Criar uma conta
    conta = ContaBancaria("João Silva", 1000)
    
    # Exibir saldo inicial
    conta.exibir_saldo()
    
    # Fazer um depósito
    conta.depositar(500)
    
    # Fazer um saque válido
    conta.sacar(200)
    
    # Tentar fazer um saque inválido
    conta.sacar(2000)
    
    # Exibir saldo final
    conta.exibir_saldo()