import os, time

"""
    Atividade 1

    Objetivo: Escreva um programa que receba o número de dias de três atividades e exiba o tempo total do projeto. Se algum valor for negativo, mostre uma mensagem informando o erro.

"""



numeros = []

a = int(input('\n\nInforme o numero de dias da atividade A: '))
numeros.append(a)
b = int(input('\nInforme o numero de dias da atividade B: '))
numeros.append(b)
c = int(input('\nInforme o numero de dias da atividade C: '))
numeros.append(c)

os.system('cls')
print(f'{numeros}\n\n')
soma = 0
aux = True

for numero in numeros:
    if numero >=0:
        soma += numero
    else:
        print(f'Erro: O numero {numero} é negativo')
        aux = False 
        break

if aux == True:
    print(f'O valor total de dias é de {soma}\n\n')
else:
    print(']nNão foi possivel realizar a soma devido ao erro')
time.sleep(3)
os.system('cls')