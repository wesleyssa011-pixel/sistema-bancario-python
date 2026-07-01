import json
import os

ARQUIVO = "usuarios.json"

# ==========================
# FUNÇÕES DE ARQUIVO
# ==========================

def carregar_dados():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return {}


def salvar_dados():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(usuarios, arquivo, indent=4, ensure_ascii=False)


usuarios = carregar_dados()


# ==========================
# FUNÇÕES VISUAIS
# ==========================

def linha():
    print("=" * 50)


def linha_menor():
    print("-" * 50)


def titulo(texto):
    linha()
    print(f"{texto:^50}")
    linha()


def pausar():
    input("\nPressione ENTER para continuar...")


# ==========================
# MENU
# ==========================

def exibir_menu():
    titulo("SISTEMA BANCÁRIO")

    print("""
[1] Cadastrar usuário
[2] Depositar
[3] Sacar
[4] Transferir
[5] Ver extrato
[6] Listar usuários
[0] Sair
""")

    linha_menor()


# ==========================
# FUNÇÕES DO SISTEMA
# ==========================

def cadastrar_usuario():
    titulo("CADASTRO DE USUÁRIO")

    nome = input("Nome: ").strip()
    cpf = input("CPF: ").strip()

    if not nome or not cpf:
        print("\nErro: preencha todos os campos.")
        pausar()
        return

    if cpf in usuarios:
        print("\nErro: este usuário já possui cadastro.")
    else:
        usuarios[cpf] = {
            "nome": nome,
            "saldo": 0,
            "extrato": []
        }

        salvar_dados()
        print("\nUsuário cadastrado com sucesso!")

    pausar()


def depositar():
    titulo("DEPÓSITO")

    cpf = input("CPF do usuário: ").strip()

    if cpf not in usuarios:
        print("\nErro: usuário não encontrado.")
        pausar()
        return

    try:
        deposito = float(input("Valor do depósito: R$ ").strip())
    except ValueError:
        print("\nErro: digite um valor numérico válido.")
        pausar()
        return

    if deposito <= 0:
        print("\nErro: o valor deve ser maior que zero.")
        pausar()
        return

    usuarios[cpf]["saldo"] += deposito
    usuarios[cpf]["extrato"].append(f"Depósito: R$ {deposito:.2f}")
    salvar_dados()

    print("\nDepósito realizado com sucesso!")
    linha_menor()
    print(f"Cliente: {usuarios[cpf]['nome']}")
    print(f"Valor depositado: R$ {deposito:.2f}")
    print(f"Saldo atual: R$ {usuarios[cpf]['saldo']:.2f}")

    pausar()


def sacar():
    titulo("SAQUE")

    cpf = input("CPF do usuário: ").strip()

    if cpf not in usuarios:
        print("\nErro: usuário não encontrado.")
        pausar()
        return

    try:
        saque = float(input("Valor do saque: R$ ").strip())
    except ValueError:
        print("\nErro: digite um valor numérico válido.")
        pausar()
        return

    if saque <= 0:
        print("\nErro: o valor deve ser maior que zero.")
        pausar()
        return

    if usuarios[cpf]["saldo"] < saque:
        print("\nErro: saldo insuficiente.")
        pausar()
        return

    usuarios[cpf]["saldo"] -= saque
    usuarios[cpf]["extrato"].append(f"Saque: R$ {saque:.2f}")
    salvar_dados()

    print("\nSaque realizado com sucesso!")
    linha_menor()
    print(f"Cliente: {usuarios[cpf]['nome']}")
    print(f"Valor sacado: R$ {saque:.2f}")
    print(f"Saldo atual: R$ {usuarios[cpf]['saldo']:.2f}")

    pausar()


def transferir():
    titulo("TRANSFERÊNCIA")

    cpf_origem = input("CPF de quem vai transferir: ").strip()
    cpf_destino = input("CPF de quem vai receber: ").strip()

    if cpf_origem not in usuarios:
        print("\nErro: usuário de origem não encontrado.")
        pausar()
        return

    if cpf_destino not in usuarios:
        print("\nErro: usuário de destino não encontrado.")
        pausar()
        return

    if cpf_origem == cpf_destino:
        print("\nErro: não é possível transferir para o mesmo usuário.")
        pausar()
        return

    try:
        valor = float(input("Valor da transferência: R$ ").strip())
    except ValueError:
        print("\nErro: digite um valor numérico válido.")
        pausar()
        return

    if valor <= 0:
        print("\nErro: o valor deve ser maior que zero.")
        pausar()
        return

    if usuarios[cpf_origem]["saldo"] < valor:
        print("\nErro: saldo insuficiente.")
        pausar()
        return

    usuarios[cpf_origem]["saldo"] -= valor
    usuarios[cpf_destino]["saldo"] += valor

    usuarios[cpf_origem]["extrato"].append(
        f"Transferência enviada para {usuarios[cpf_destino]['nome']}: R$ {valor:.2f}"
    )

    usuarios[cpf_destino]["extrato"].append(
        f"Transferência recebida de {usuarios[cpf_origem]['nome']}: R$ {valor:.2f}"
    )

    salvar_dados()

    print("\nTransferência realizada com sucesso!")
    linha_menor()
    print(f"De: {usuarios[cpf_origem]['nome']}")
    print(f"Para: {usuarios[cpf_destino]['nome']}")
    print(f"Valor: R$ {valor:.2f}")
    print(f"Saldo atual: R$ {usuarios[cpf_origem]['saldo']:.2f}")

    pausar()


def extrato():
    titulo("EXTRATO")

    cpf = input("CPF do usuário: ").strip()

    if cpf not in usuarios:
        print("\nErro: usuário não encontrado.")
        pausar()
        return

    print(f"\nCliente: {usuarios[cpf]['nome']}")
    linha_menor()

    if not usuarios[cpf]["extrato"]:
        print("Nenhuma movimentação registrada.")
    else:
        for movimentacao in usuarios[cpf]["extrato"]:
            print(f"- {movimentacao}")

    linha_menor()
    print(f"Saldo atual: R$ {usuarios[cpf]['saldo']:.2f}")

    pausar()


def listar_usuarios():
    titulo("LISTA DE USUÁRIOS")

    if not usuarios:
        print("Nenhum usuário cadastrado.")
        pausar()
        return

    for cpf, dados in usuarios.items():
        print(f"Nome: {dados['nome']}")
        print(f"CPF: {cpf}")
        print(f"Saldo: R$ {dados['saldo']:.2f}")
        linha_menor()

    pausar()


def sair():
    titulo("SAIR DO SISTEMA")

    resposta = input("Deseja realmente sair? [s/n]: ").strip().lower()

    if resposta == "s":
        print("\nEncerrando o sistema...")
        print("Obrigado por usar o Sistema Bancário!")
        return True

    return False


# ==========================
# INÍCIO DO PROGRAMA
# ==========================

while True:
    exibir_menu()

    opcao = input("Escolha uma opção: ").strip()

    match opcao:
        case "1":
            cadastrar_usuario()
        case "2":
            depositar()
        case "3":
            sacar()
        case "4":
            transferir()
        case "5":
            extrato()
        case "6":
            listar_usuarios()
        case "0":
            if sair():
                break
        case _:
            print("\nOpção inválida. Tente novamente.")
            pausar()