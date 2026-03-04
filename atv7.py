import os, time

"""
    Atividade 7

    Objetivo: Escreva um programa que receba como entrada a distancia percorrida e informe o valor do pedagio conforme a distancia informada.

"""

distance = float(input('\n\nInforme a distancia percorrida: '))

print(f'\n\nDistancia (km) informada foi de {distance} km. \nCalculando valor...')
time.sleep(3)
os.system('cls')

if distance < 100:
    print(f'\n\nO valor do pedágio será de R$10,00. Distância: {distance} km')
    time.sleep(3)
    os.system('cls')
elif 100 <= distance < 200:
    print(f'\n\nO valor do pedágio será de R$20,00. Distância: {distance} km')
    time.sleep(3)
    os.system('cls')
elif distance >= 200:
    print(f'\n\nO valor do pedágio será de R$30,00. Distância: {distance} km')
    time.sleep(3)
    os.system('cls')