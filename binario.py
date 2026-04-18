num = input('Digite um numero binario: ')

n = len(num) - 1
decimal = 0

for d in num: 
    decimal = decimal + int(d)**2**n
    n = n - 1

#print('O binario %s equivale a %d na base decimal.' %(num,decimal))
print(f'O binario {num} equivale a {decimal} na base decimal.')