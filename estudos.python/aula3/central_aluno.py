import os
import time

# Função para limpar a tela
def limpar_tela():
    os.system("cls")  # Windows

opcao = 0

# Enquanto o usuário não digitar uma opção válida, o menu continua aparecendo
while opcao < 1 or opcao > 3:

    print("===================================")
    print("         Central do aluno           ")
    print("===================================")
    print("1 - Consultar notas e faltas ")
    print("2 - Enviar sua dúvida para o professor  ")
    print("3 - Sair ")
    print("===================================")

    opcao = int(input("Digite uma opção (1 a 3): "))

    if opcao < 1 or opcao > 3:
        print("\nopção inválida!")
        time.sleep(2)
        limpar_tela()

# Se digitou certo, limpa a tela
limpar_tela()

# Opção 1
if opcao == 1:
    limpar_tela
    print("===================================")
    print("Nome: Larissa Rocha")
    print("Disciplina: Programação")
    print("Sua falta é 2 dias")
    print("Sua nota é 8/10")
    print("===================================")

# Opção 2
elif opcao == 2:
    limpar_tela
    print("===================================")
    print("           Tela de Dúvidas         ")
    print("===================================")

    duvida = (input("Qual a sua dúvida:"))

    print("\nA sua dúvida foi enviada para o professor.")
    print("Por favor, aguarde uma resposta ")
    print("===================================")

# Opção 3
elif opcao == 3:
    limpar_tela
    print("===================================")
    print("          Sessão finalizada!       ")
    print("===================================")