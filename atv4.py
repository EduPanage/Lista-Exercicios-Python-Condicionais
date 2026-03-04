import os, time

"""
    Atividade 4

    Objetivo: Receber um valor total de despesas que deve ser informado pelo usuario e informar se ele ultrapassou o limite estipulado

"""

limit = float(input('\n\nInforme o limite de orçamento para este mês: '))

expenses = float(input('\n\nDigite o total de despesas deste mês: '))

print('\n\nRealizando calculo...')
time.sleep(2)
os.system('cls')

if expenses >= limit:
    print('\n\nAtenção! Você ultrapassou o limite do seu orçamento para este mês!')
    time.sleep(3)
    os.system('cls')
else:
    print(f'\n\nO seu gasto de R${expenses:.2f} está dentro do seu orçamento de R${limit:.2f}!\n\n')
    time.sleep(3)
    os.system('cls')