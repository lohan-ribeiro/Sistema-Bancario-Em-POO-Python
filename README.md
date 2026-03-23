# Sistema-Bancario-Em-POO-Python
Implementação de um sistema bancário em Python baseado em Programação Orientada a Objetos (POO), responsável por armazenar e gerenciar dados de clientes e contas bancárias, além de permitir operações como depósitos, saques e transferências.

## 🎯 Objetivo
Implementar um sistema bancário aplicando na prática os principais conceitos de POO em Python, como:

- Encapsulamento;
- Herança;
- Polimorfismo;
- Classes Abstratas.

## Diagrama UML
```mermaid
classDiagram

class Cliente {
  - endereco: str
  - contas: list
  + realizar_transacao(conta : Conta, transacao: Transacao)
  + adicionar_conta(conta : Conta)
}

class PessoaFisica {
  - cpf: str
  - nome: str
  - data_nascimento: date
}

class Conta {
  - saldo: float
  - numero: int
  - agencia: str
  - cliente: Cliente
  - historico: Historico
  + saldo() : float
  + nova_conta(cliente : Cliente, numero : int) : Conta
  + sacar(valor : float) : bool
  + depositar(valor : float) : bool
}

class ContaCorrente {
  - limite: float
  - limite_saques: int
}

class Historico {
  + adicionar_transacao(transacao : Transacao)
}

class Transacao {
  <<interface>>
  + registrar(conta : Conta)
}

class Deposito {
  - valor: float
}

class Saque {
  - valor: float
}

Cliente "1" --> "*" Conta
Cliente "realiza" --> "*" Transacao
Conta --> "1" Historico
Historico --> "*" Transacao

PessoaFisica --|> Cliente
ContaCorrente --|> Conta

Deposito --|> Transacao
Saque --|> Transacao
```
## ⚙️ Funcionalidades
- 👤 Cadastro de clientes (Pessoa Física);
- 🏦 Criação de contas bancárias;
- 💰 Depósitos;
- 💸 Saques com limite;
- 📜 Registro de histórico de transações.

## 📌 Melhorias

- [ ] Melhorar a interface do usuário (CLI interativa e futura API web)
- [ ] Implementar persistência de dados com SQLite
- [ ] Refatorar o código em camadas (models, services, repositories)
- [ ] Adicionar testes automatizados com pytest e integração contínua (CI)
- [ ] Implementar novas funcionalidades (transferência entre contas e novos tipos de conta)
            
## 📚 Estrutura do Projeto

```
Sistema-Bancario-Em-POO-Python/  
├── src/  
│   └── main.py           Fonte do programa.
├── .gitignore
├── LICENSE
└── README.md  
```
## 🚀 Como executar o projeto
#### Clonar o repositório
```
git clone https://github.com/lohan-ribeiro/Sistema-Bancario-Em-POO-Python.git
```

#### Acessar a pasta
```
cd Sistema-Bancario-Em-POO-Python
```

#### Executar o projeto
```
python main.py
```

# ⚠️ Aviso
Todos os dados usados neste projeto são fictícios e usados apenas para fins educacionais.
