from abc import ABC, abstractmethod
from datetime import datetime


class Conta:

    def __init__(self, numero, cliente):
        self._saldo = 0.0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente
        self._historico = Historico()

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return self._saldo
    
    @property
    def numero(self):
        return self._numero
    
    @property
    def agencia(self):
        return self._agencia
    
    @property
    def cliente(self):
        return self._cliente
    
    @property
    def historico(self):
        return self._historico
    
    
    def sacar(self, valor):
        saldo = self._saldo
        excedeu_saldo = valor > saldo

        if excedeu_saldo:
            print("Operação falhou! Você não possui saldo insuficiente.")
        elif valor > 0:
            self._saldo -= valor
            print("Saque realizado com sucesso!")
            return True
        else:
            print("Operação falhou! Valor informado é inválido.")
            return False

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print("Deposito realizado com sucesso!")
        else:
            print("Operação falhou! Valor informado é inválido.")
            return False

        return True
    
    def info_conta(self):
        return f"""
            Cliente: {self.cliente} 
            Saldo: {self.saldo} 
            Agencia: {self.agencia} 
            Numero: {self.numero} 
            historico: {self.historico.transacoes}
        """

class ContaCorrente(Conta):

    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques

    def sacar(self, valor):
        numero_saques = len([transacao for transacao in self.historico.transacoes if transacao["tipo"] == Saque.__name__])
        excedeu_limite = valor > self.limite
        excedeu_saques = numero_saques >= self.limite_saques

        if excedeu_limite:
            print("Operação falhou! Valor do saque excede o limite.")
        elif excedeu_saques:
            print("Operação falho! Número de saques excedido.")
        else:
            return super().sacar(valor)
        
    def __str__(self):
        return f""""
            Agência:{self.agencia}
            C/C:{self.numero}
            Titular:{self.cliente.nome}
        """

class Historico:

    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self):
        return self._transacoes

    def add_transacao(self, transacao):
        self._transacoes.append(
            {
                "tipo": transacao.__class__.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
            }
        )

class Cliente:

    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def add_conta(self, conta):
        self.contas.append(conta)

class PessoaFisica(Cliente):

    def __init__(self, cpf, nome, data_nascimento, endereco):
        super().__init__(endereco)
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento  

class Transacao(ABC):

    @property
    @abstractmethod
    def valor(self):
        pass

    @classmethod
    @abstractmethod
    def registrar(self, conta):
        pass
    
class Depositar(Transacao):

    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor
    
    def registrar(self, conta):
        sucesso_transacao = conta.depositar(self.valor)

        if sucesso_transacao:
            conta.historico.add_transacao(self)

class Saque(Transacao):
     
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta):
        sucesso_transação = conta.sacar(self.valor)

        if sucesso_transação:
            conta.historico.add_transacao(self)


self = ContaCorrente(100, "lohan") #Criação da conta corrente

deposito = Depositar(1000) # Método de transação (i.e deposito)

pessoa = PessoaFisica(12345678900, "lohan", 2/2/2222, "rua 123456") # Criação do cliente

pessoa.add_conta(self) # Associando o cliente a conta corrente
pessoa.realizar_transacao(self, deposito) # Associando o deposito a conta

# Informações da conta
print(self.info_conta())

saque = Saque(450) 
pessoa.realizar_transacao(self, saque)

print(self.info_conta())



