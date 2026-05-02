
from abc import ABC, abstractmethod, abstractproperty, abstractclassmethod

class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)

class PessoaFisica(Cliente):
    def __init__(self, nome, data_nascimento, cpf, endereco):
        super().__init__(endereco)
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.cpf = cpf

class Conta:
    def __init__(self, _saldo, _numero, _agencia, _cliente, _historico):
        self.saldo = _saldo
        self.numero = _numero
        self.agencia = _agencia
        self.cliente = _cliente
        self.historico = _historico

    def saldo(self):
        return self.saldo
    
    @classmethod
    def nova_conta(cls, _saldo, _numero, _agencia, _cliente, _historico):
        return cls(_saldo, _numero, _agencia, _cliente, _historico)


    def sacar(self, _valor):
        if _valor > self.saldo:
            print("Saldo insuficiente para saque.")
            return False    
        
        else:
            self.saldo -= _valor
            self.historico.append(f"Saque: R${_valor:.2f}")
            return True

    def depositar(self, _valor):
        self.saldo += _valor
        self.historico.append(f"Depósito: R${_valor:.2f}")
        return True

    
class ContaCorrente(Conta):
    def __init__(self, _saldo, _numero, _agencia, _cliente, _historico, _limite, _limite_saques):
        super().__init__(_saldo, _numero, _agencia, _cliente, _historico)
        self.limite = _limite
        self.limite_saques = _limite_saques

    def sacar(self, _valor):
        if _valor > self.saldo + self.limite:
            print("Saldo insuficiente para saque.")
            return False    
        
        self.saldo -= _valor
        self.historico.append(f"Saque: R${_valor:.2f}")
        return True


class Historico:
    def __init__(self):    
        self.transacao = [] 
    def adicionar_transacao(self, transacao):
        self.transacao.append(transacao)

    @abstractmethod
    def registrar_transacao(self, transacao):
        pass
        



                   