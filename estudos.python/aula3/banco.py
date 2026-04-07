import os # é uma importação que usa para limpar o terminal 
import time # delimita o tempo 

# Função para limpar a tela 
def limpar_tela():
    os.system("cls") #windows


print("=================================")
print ("Bem-vindo ao seu Banco ")
print("=================================")


nome = (input("Por gentileza digite seu nome :"))

print("Selecione")
print("[1] - Para verificar seu saldo")
print("[2] Extrato")
print("[3] Empréstimo")

opcao = int(input("Qual operação você deseja , seguir: "))

if opcao <= 1 : 
    print("O seu saldo é de 000,00");
elif opcao <= 2 :
    print("O seu extrato do último 5 dias é 000,00");
else:
    print("Vamos verificar")




#opção de retorno