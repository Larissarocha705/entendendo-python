# soma de dois valores do tipo float, e mostre na tela a soma dos dois valores  

# declaramos uma variavel que se chama "num1", colocamos um tipo que é o float um número de ponto flutuante (decimais)
# colocamos o input que é a entrada de dados , pois queremos que o usuário digite o valor para realizamos a soma e ter uma interação 
num1 = float(input("Digite o primeiro número decimal: "))
num2 = float(input("Digite o segundo número decimal: "))

# declaramos uma variavel "soma" onde ela efetua a adição das variaveis declaradas acima 
soma = num1 + num2 

# o print ele escreve na tela a soma dos valores digitados, ele atua como uam saída de dados 
print("A soma dos números", num1 ,"e", num2 , "é", soma )