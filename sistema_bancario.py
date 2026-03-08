from datetime import datetime
import getpass

# Classe base Conta
class Conta:
    def __init__(self, agencia, numero_conta, usuario, senha):
        self.agencia = agencia
        self.numero_conta = numero_conta
        self.usuario = usuario
        self.senha = senha
        self.valorConta = 0.0
        self.saques = []
        self.depositos = []

    def deposito(self, valor):
        if valor > 0:
            self.valorConta += valor
            data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            self.depositos.append((data, valor))
            print(f"O valor de R${valor:.2f} foi depositado com sucesso.")
        else:
            print("Erro: O valor deve ser positivo e maior que zero.")

    def realizar_saque(self, valor):
        raise NotImplementedError("Este método será implementado nas subclasses.")

    def exibir_extrato(self):
        print("\n------ EXTRATO COMPLETO ------")

        print("\n>> DEPÓSITOS:")
        if self.depositos:
            for i, (data, valor) in enumerate(self.depositos, 1):
                print(f"{i}. Data: {data} | Valor: R${valor:.2f}")
        else:
            print("Nenhum depósito realizado.")

        print("\n>> SAQUES:")
        if self.saques:
            for i, (data, valor) in enumerate(self.saques, 1):
                print(f"{i}. Data: {data} | Valor: R${valor:.2f}")
        else:
            print("Nenhum saque realizado.")

        print(f"\n>> Saldo atual: R${self.valorConta:.2f}")
        print("------------------------------")


# Subclasse ContaCorrente
class ContaCorrente(Conta):
    def __init__(self, agencia, numero_conta, usuario, senha):
        super().__init__(agencia, numero_conta, usuario, senha)
        self.limiteDiario = 3

    def realizar_saque(self, valor):
        if len(self.saques) >= self.limiteDiario:
            print("Erro: Você já atingiu o limite diário de saques!")
        elif valor <= 0:
            print("Erro: O valor deve ser maior que zero!")
        elif self.valorConta < valor:
            print("Erro: Saldo insuficiente para saque!")
        else:
            self.valorConta -= valor
            data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            self.saques.append((data, valor))
            print(f"[Conta Corrente] Saque de R${valor:.2f} realizado com sucesso!")


# Subclasse ContaPoupanca
class ContaPoupanca(Conta):
    def __init__(self, agencia, numero_conta, usuario, senha):
        super().__init__(agencia, numero_conta, usuario, senha)
        self.limiteDiario = 1

    def realizar_saque(self, valor):
        if len(self.saques) >= self.limiteDiario:
            print("Erro: Limite de saques da poupança atingido.")
        elif valor <= 0:
            print("Erro: Valor inválido.")
        elif self.valorConta < valor:
            print("Erro: Saldo insuficiente.")
        else:
            self.valorConta -= valor
            data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            self.saques.append((data, valor))
            print(f"[Conta Poupança] Saque de R${valor:.2f} realizado com sucesso!")


# Classe principal do banco
class bancoDio:
    def __init__(self):
        self.contas = {}
        self.usuario_logado = None

    def criar_conta(self):
        print("\n----- Criar Conta -----")
        agencia = input("Agência: ").strip()
        numero_conta = input("Número da Conta: ").strip()

        if numero_conta in self.contas:
            print("Erro: Esta conta já existe.")
            return

        usuario = input("Nome do Usuário: ").strip()
        senha = getpass.getpass("Crie sua senha: ")
        tipo = input("Tipo de conta (1 - Corrente | 2 - Poupança): ")

        if tipo == "1":
            conta = ContaCorrente(agencia, numero_conta, usuario, senha)
        elif tipo == "2":
            conta = ContaPoupanca(agencia, numero_conta, usuario, senha)
        else:
            print("Tipo de conta inválido.")
            return

        self.contas[numero_conta] = conta
        print(f"Conta {numero_conta} criada com sucesso para {usuario}!")

    def login_conta(self):
        print("\n----- Login -----")
        numero_conta = input("Número da conta: ").strip()
        senha = getpass.getpass("Senha: ")

        conta = self.contas.get(numero_conta)
        if conta and conta.senha == senha:
            self.usuario_logado = conta
            print(f"Bem-vindo(a), {conta.usuario}!")
            return True
        else:
            print("Conta ou senha inválida.")
            return False

    def logout(self):
        if self.usuario_logado:
            print(f"{self.usuario_logado.usuario} saiu da conta.")
            self.usuario_logado = None


# Função para executar ações
def executar_opcao(opcao, banco):
    if banco.usuario_logado is None:
        if opcao == "1":
            banco.criar_conta()
        elif opcao == "2":
            banco.login_conta()
        elif opcao == "0":
            print("Obrigado por usar o BancoDio. Até logo!")
            return False
        else:
            print("Opção inválida.")
        return True
    else:
        conta = banco.usuario_logado
        if opcao == "1":
            try:
                valor = float(input("Valor do depósito: "))
                conta.deposito(valor)
            except ValueError:
                print("Digite um valor válido.")
        elif opcao == "2":
            try:
                valor = float(input("Valor do saque: "))
                conta.realizar_saque(valor)
            except ValueError:
                print("Valor inválido.")
        elif opcao == "3":
            conta.exibir_extrato()
        elif opcao == "4":
            banco.logout()
        elif opcao == "0":
            print("Saindo do sistema...")
            return False
        else:
            print("Opção inválida.")
        return True


# Menu principal
def main():
    banco = bancoDio()
    while True:
        if banco.usuario_logado is None:
            print("\n----- BancoDio -----")
            print("1 - Criar Conta")
            print("2 - Login")
            print("0 - Sair")
        else:
            print(f"\n----- Conta de {banco.usuario_logado.usuario} -----")
            print("1 - Depositar")
            print("2 - Sacar")
            print("3 - Ver Extrato")
            print("4 - Logout")
            print("0 - Sair")

        opcao = input("Escolha uma opção: ")
        if not executar_opcao(opcao, banco):
            break

if __name__ == "__main__":
    main()
