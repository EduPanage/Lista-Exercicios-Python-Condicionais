import os, time

"""
    Atividade 9

    Objetivo: Escreva um programa que receba de entrada o valor da renda mensal e a parcela desejada. Calculando e informando se está acima de 30% ou não.
"""

income = float(input('\n\nInforme a renda mensal em reais: '))
times = float(input('\n\nInforme o valor da parcela desejada: '))

print(f'\n\nSua renda mensal é de R${income:.2f} e a parcela desejada é de R${times:.2f}.')
print('Validando empréstimo...')
time.sleep(3)
os.system('cls')

min = 2500 * 0.3

if times > min:
    print(f'\n\nEmpréstimo Negado! A parcela deseja R${times:.2f} é maior que 30% de sua renda mensal (R${min:.2f})')
    time.sleep(3.5)
    os.system('cls')
elif income < 2000:
    print(f'\n\nEmpréstimo Negado! O valor da sua renda mensal R${income:.2f} é menor que a margem minima de R$2000,00')
    time.sleep(3.5)
    os.system('cls')
elif income >= 2000 and times <= min:
    print(f'\n\nEmpréstimo Autorizado!')
    time.sleep(3.5)
    os.system('cls')
