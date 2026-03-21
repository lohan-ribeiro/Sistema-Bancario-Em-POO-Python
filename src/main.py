from abc import ABC, abstractmethod
from datetime import datetime



class Conta:
    pass

class ContaCorrente(Conta):
    pass

class Historico:
    def add_transacao(self, transacao):
        pass

class Cliente:
    def __init__(self, endereco, contas):
        self._enderecos = endereco
        self._contas = contas

    def realizar_transacao(self, conta, transacao):
        pass

    def add_conta(self, conta):
        pass

class PessoaFisica(Cliente):
    def __init__(self, cpf, nome, data_nascimento):
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento
       

class Transacao(ABC):

    @classmethod
    @abstractmethod
    def registrar():
        pass
    

class Depositar(Transacao):
    
    def registrar(self, valor):
        pass

class Saque(Transacao):
     
     def registrar(self, valor):
        pass