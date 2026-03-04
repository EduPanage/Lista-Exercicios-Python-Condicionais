import os, time

"""
    Atividade 8

    Objetivo: Escreva um programa que receba um numero e informe se trata-se de um numero par ou impar.
"""

number = int(input('\n\nInforme o número: '))

print(f'\n\nNúmero informado é {number}.\nValidando...')
time.sleep(2.5)
os.system('cls')

if number % 2 == 0:
    print(f'\n\nO número {number} é par!\n\n')
    time.sleep(3)
    os.system('cls')
else: 
    print(f'\n\nO número {number} é impar!\n\n')
    time.sleep(2.5)
    os.system('cls')
