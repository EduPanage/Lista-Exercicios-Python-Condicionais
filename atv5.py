import os, time

"""
    Atividade 5

    Objetivo: Escreva um programa que receba como entrada a hora em formato int para validar o acesso a um sistema, informado como status negado ou autorizado.

"""

temp = int(input('\n\nInforme a data atual (formato 24 horas): '))

print('\n\nValidando acesso...')
time.sleep(2)
os.system('cls')

if 8 < temp < 18:
    print('\n\nAcesso autorizado!\n\n')
    time.sleep(2)
    os.system('cls')
else:
    print('\n\nAcesso negado!\n\n')
    time.sleep(2)
    os.system('cls')