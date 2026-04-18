from random import *

num = randint(0,10)
i = 0 
controle = 0 

while controle == 0:
    i = i + 1
    x = int(input('Digite um numero inteiro: '))
    if num == x:
        print(f'Parabens, voce acertou em {i} tentativas')
        controle = 1 
    elif num > x: 
        print('O numero pensado é maior')
    else: 
        print('O numero pensado é menor')







