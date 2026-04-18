contador = 0 
soma = 0 
resp = "s"

while resp == "s" or resp == "S":
    num = float(input('Digite um numero: '))
    soma = soma + num 
    contador = contador + 1
    resp = input('Deseja continuar (S/N)?: ')

media = soma / contador 
print(f"A media dos numeros digitados é {media:.2f}")