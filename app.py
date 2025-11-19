import json
from models.conta_corrente import ContaCorrente
from models.conta_poupanca import ContaPoupanca

CAMINHO = "data/contas.json"

# Funções de salvar/carregar
def salvar(contas):
    with open(CAMINHO, "w", encoding="utf-8") as arq:
        json.dump([c.to_dict() for c in contas], arq, indent=4)

def carregar():
    try:
        with open(CAMINHO, "r", encoding="utf-8") as arq:
            dados = json.load(arq)
    except FileNotFoundError:
        return []

    contas = []
    for item in dados:
        if item["tipo"] == "ContaCorrente":
            contas.append(ContaCorrente(item["titular"], item["saldo"], item["limite"]))
        else:
            cp = ContaPoupanca(item["titular"], item["saldo"])
            cp.cofrinho = item.get("cofrinho", 0)
            contas.append(cp)
    return contas

# Função para buscar conta pelo nome
def buscar_conta(contas, titular):
    for c in contas:
        if c.titular == titular:
            return c
    print("Conta não encontrada.")
    return None

# Menu principal
def menu():
    contas = carregar()

    while True:
        print("\n=== MENU BANCO ===")
        print("1 - Criar Conta Corrente")
        print("2 - Criar Conta Poupança")
        print("3 - Depositar")
        print("4 - Sacar")
        print("5 - Transferir")
        print("6 - Extrato")
        print("7 - Salvar e sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Titular: ")
            contas.append(ContaCorrente(nome))
        elif opcao == "2":
            nome = input("Titular: ")
            contas.append(ContaPoupanca(nome))
        elif opcao == "3":
            nome = input("Titular: ")
            conta = buscar_conta(contas, nome)
            if conta:
                valor = float(input("Valor: "))
                conta.depositar(valor)
        elif opcao == "4":
            nome = input("Titular: ")
            conta = buscar_conta(contas, nome)
            if conta:
                valor = float(input("Valor: "))
                conta.sacar(valor)
        elif opcao == "5":
            origem = input("Conta origem: ")
            destino = input("Conta destino: ")
            valor = float(input("Valor: "))
            c_origem = buscar_conta(contas, origem)
            c_destino = buscar_conta(contas, destino)
            if c_origem and c_destino:
                if valor > 0 and valor <= c_origem.saldo:
                    c_origem.sacar(valor)
                    c_destino.depositar(valor)
                else:
                    print("Transferência inválida.")
        elif opcao == "6":
            for c in contas:
                c.extrato()
        elif opcao == "7":
            salvar(contas)
            print("Contas salvas. Saindo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()