import os, time

"""
    Atividade 3

    Objetivo: Escrever um programa que receba o peso e a latura do usuario, calcule o IMC e exiba uma mensagem informando o resultado

"""

print('\n\nCALCULO DE IMC SIMPLIFICADO')

weight = float(input('\n\nDigite seu peso: '))
height = float(input('\nDigite sua altura: '))

imc = weight / (height * 2)

os.system('cls')
print('\n\nCalculando seu IMC...')
time.sleep(2)

if imc < 18.5:
    print(f'\n\nSeu IMC é: {imc:.2f}')
    print('\nVoce está abaixo do peso!')
    time.sleep(2)
    os.system('cls')
elif 18.5 <= imc < 25:
    print(f'\n\nSeu IMC é: {imc:.2f}')
    print('\nPeso normal!')
    time.sleep(2)
    os.system('cls')
elif imc >= 25:
    print(f'\n\nSeu IMC é: {imc:.2f}')
    print('\nVoce esta acima do peso!')
    time.sleep(2)
    os.system('cls')