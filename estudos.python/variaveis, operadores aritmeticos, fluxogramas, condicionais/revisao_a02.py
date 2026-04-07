# peço ao usuario que insira 3 notas , no qual eu calculo a média se o resultado for maior ou igual a 6 aprovado se não reprovado 


nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))

media =(nota1 + nota2 + nota3) /3

print("Media:", media)

if media >=  6: 
    print("APROVADO")
else :
    print("REPROVADO")