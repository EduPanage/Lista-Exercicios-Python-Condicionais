import os, time

"""
    Atividade 2

    Objetivo:  Escreva um programa que registra a temperatura informada pelo usuario e valide se a temperatura esta acima de 25 graus

"""

print('\n\nMONITORAMENTO DE TEMPERATURA')
time.sleep(2)
os.system('cls')
temp = float(input('\nInforme a temperatura atual do ambiente: '))

if temp > 25:
    print(f'\nAlerta! Temperatura acima do limite permitido!')
    print('\nFavor regule a temperatura do ambiente!')
    time.sleep(3)
    os.system('cls')
else:
    print('\nA Temperatura está dentro do limite permitido!')
    time.sleep(3)
    os.system('cls')